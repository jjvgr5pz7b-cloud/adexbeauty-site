"""Exercise the real PHP endpoint with a local mail capture, never a real recipient."""
import email
import json
import os
from pathlib import Path
import shutil
import socket
import subprocess
import tempfile
import time
import unittest
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen


class EnquiryTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory(prefix='adex-form-test-')
        cls.root = Path(cls.temp.name)
        (cls.root/'sessions').mkdir()
        (cls.root/'api').mkdir()
        shutil.copy2(Path(__file__).with_name('enquiry.php'), cls.root/'api/enquiry.php')
        cls.capture = cls.root/'capture.py'
        cls.capture.write_text('#!/usr/bin/env python3\nimport sys\nfrom pathlib import Path\np=Path(__file__).parent\ndata=sys.stdin.buffer.read()\nif (p/"fail").exists(): sys.exit(1)\nwith (p/"mail.eml").open("ab") as f: f.write(data+b"\\n---END---\\n")\n')
        cls.capture.chmod(0o700)
        with socket.socket() as sock:
            sock.bind(('127.0.0.1', 0))
            port = sock.getsockname()[1]
        cls.url = f'http://127.0.0.1:{port}/api/enquiry.php'
        cls.proc = subprocess.Popen([
            shutil.which('php'), '-d', f'sendmail_path={cls.capture}',
            '-d', f'session.save_path={cls.root}/sessions', '-d', f'sys_temp_dir={cls.root}',
            '-S', f'127.0.0.1:{port}', '-t', str(cls.root),
        ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        for _ in range(50):
            try:
                with urlopen(cls.url, timeout=1):
                    break
            except URLError:
                time.sleep(.05)
        else:
            raise RuntimeError('PHP server failed to start')

    @classmethod
    def tearDownClass(cls):
        cls.proc.terminate()
        cls.proc.wait(timeout=5)
        cls.temp.cleanup()

    def request(self, data=None, cookie='', origin='https://www.adexbeauty.com', method=None):
        request = Request(self.url, data=None if data is None else urlencode(data, doseq=True).encode(), method=method)
        request.add_header('Origin', origin)
        if cookie:
            request.add_header('Cookie', cookie)
        try:
            response = urlopen(request, timeout=5)
        except HTTPError as error:
            response = error
        return response.status, json.loads(response.read()), response.headers

    def test_delivery_security_and_retry(self):
        status, token, headers = self.request()
        self.assertEqual(status, 200)
        cookie = headers['Set-Cookie'].split(';')[0]
        self.assertIn('secure', headers['Set-Cookie'].lower())
        self.assertIn('httponly', headers['Set-Cookie'].lower())
        self.assertIn('samesite=lax', headers['Set-Cookie'].lower())
        self.assertIn('no-store', headers['Cache-Control'])
        valid = dict(name='Anna Żółć', company='Marka A&B', email='buyer@example.com',
                     category='sheet', message='Test polskich znaków.\nDruga linia.', lang='pl', csrf=token['token'])
        self.assertEqual(self.request(valid)[0], 403)
        self.assertEqual(self.request(valid, cookie, origin='https://example.org')[0], 403)
        self.assertEqual(self.request(method='PUT')[0], 405)
        for field, value in [('email', 'bad'), ('email', 'a@example.com\r\nBcc: other@example.com'),
                             ('name[]', ['one', 'two']), ('name', 'x'*121), ('category', 'unknown'),
                             ('lang', 'xx'), ('website', 'spam'), ('message', '')]:
            invalid = dict(valid, **{field: value})
            self.assertEqual(self.request(invalid, cookie)[0], 422, (field, value))
        self.assertEqual(self.request(dict(valid, message='x'*33000), cookie)[0], 413)
        self.assertFalse((self.root/'mail.eml').exists())
        # A transport failure must never become a success response.
        (self.root/'fail').touch()
        self.assertEqual(self.request(valid, cookie)[0], 503)
        (self.root/'fail').unlink()
        status, accepted, _ = self.request(valid, cookie)
        self.assertEqual(status, 202)
        self.assertTrue(accepted['ok'])
        self.assertTrue(accepted['reference'].startswith('ADEX-'))
        message = email.message_from_bytes((self.root/'mail.eml').read_bytes().split(b'\n---END---')[0])
        self.assertEqual(message['To'], 'kontakt@adexbeauty.com')
        self.assertEqual(message['Reply-To'], 'buyer@example.com')
        self.assertIn('kontakt@adexbeauty.com', message['From'])
        self.assertIn('Anna Żółć', message.get_payload(decode=True).decode('utf-8'))
        self.assertIn('Maski w płachcie', message.get_payload(decode=True).decode('utf-8'))
        retry = self.request(valid, cookie)
        self.assertEqual(retry[1], accepted)
        self.assertEqual((self.root/'mail.eml').read_bytes().count(b'---END---'), 1)
        for number in range(4):
            self.assertEqual(self.request(dict(valid, lang='en', message=f'Another enquiry {number}'), cookie)[0], 202)
        self.assertEqual(self.request(dict(valid, message='Over the hourly limit'), cookie)[0], 429)
        self.assertEqual((self.root/'mail.eml').read_bytes().count(b'---END---'), 5)
        state = next(self.root.glob('adex-enquiry-*.json')).read_text()
        self.assertNotIn('buyer@example.com', state)
        self.assertNotIn('127.0.0.1', state)
        self.assertNotIn('Anna', state)


if __name__ == '__main__':
    unittest.main()
