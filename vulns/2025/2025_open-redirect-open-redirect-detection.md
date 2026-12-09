---
title: 'open-redirect: Open Redirect Detection'
cve: ''
severity: 中危
type: ''
vendor: ''
product: open-redirect
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/dast/vulnerabilities/redirect/open-redirect.yaml
biupoc_url: https://poc.biu.life/ti/9IAZPK2zpzeb51KlPXThKRRITKX8Cby8Uv2VETRiqaj8Iu0XXsPKjUyhKZwwHemBuRX8VXpm
references:
- https://owasp.org/www-community/attacks/open_redirect
- https://learn.snyk.io/lesson/open-redirect/
- https://medium.com/@360Security/hunting-for-open-redirect-vulnerabilities-a-beginner-to-expert-guide-c33dd1ac1875
- https://cwe.mitre.org/data/definitions/601.html
- https://github.com/0xKayala/OpenRedirector
- https://www.stackhawk.com/blog/what-is-open-redirect/
- https://www.fastly.com/blog/open-redirects-real-world-abuse-and-recommendations
- https://brightsec.com/blog/open-redirect-vulnerabilities/
- https://hackviser.com/tactics/pentesting/web/open-redirect
- https://portswigger.net/kb/issues/00500100_open-redirection-reflected
- https://www.invicti.com/web-vulnerability-scanner/vulnerabilities/open-redirection
- https://github.com/topics/open-redirect
---

# open-redirect: Open Redirect Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9IAZPK2zpzeb51KlPXThKRRITKX8Cby8Uv2VETRiqaj8Iu0XXsPKjUyhKZwwHemBuRX8VXpm) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：open-redirect
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

No description available.

## PoC

```yaml
id: open-redirect

info:
  name: Open Redirect Detection
  author: princechaddha,AmirHossein Raeisi
  severity: medium
  metadata:
    max-request: 1
  tags: redirect,dast,vuln

http:
  - pre-condition:
      - type: dsl
        dsl:
          - 'method == "GET"'

    payloads:
      redirect:
        - "oast.me"

    fuzzing:
      - part: query
        mode: single
        keys:
          - AuthState
          - URL
          - _url
          - callback
          - checkout
          - checkout_url
          - content
          - continue
          - continueTo
          - counturl
          - data
          - dest
          - dest_url
          - destination
          - dir
          - document
          - domain
          - done
          - download
          - feed
          - file
          - file_name
          - file_url
          - folder
          - folder_url
          - forward
          - from_url
          - go
          - goto
          - host
          - html
          - http
          - https
          - image
          - image_src
          - image_url
          - imageurl
          - img
          - img_url
          - include
          - langTo
          - load_file
          - load_url
          - login_to
          - login_url
          - logout
          - media
          - navigation
          - next
          - next_page
          - open
          - out
          - page
          - page_url
          - pageurl
          - path
          - picture
          - port
          - proxy
          - r
          - r2
          - redir
          - redirect
          - redirectUri
          - redirectUrl
          - redirect_to
          - redirect_uri
          - redirect_url
          - reference
          - referrer
          - req
          - request
          - ret
          - retUrl
          - return
          - returnTo
          - return_path
          - return_to
          - return_url
          - rt
          - rurl
          - show
          - site
          - source
          - src
          - target
          - to
          - u
          - uri
          - url
          - val
          - validate
          - view
          - window
          - back
          - cgi
          - follow
          - home
          - jump
          - link
          - location
          - menu
          - move
          - nav
          - orig_url
          - out_url
          - query
          - auth
          - callback_url
          - confirm_url
          - destination_url
          - domain_url
          - entry
          - exit
          - forward_url
          - go_to
          - goto_url
          - home_url
          - image_link
          - load
          - logout_url
          - nav_to
          - origin
          - page_link
          - redirect_link
          - ref
          - referrer_url
          - return_link
          - return_to_url
          - source_url
          - target_url
          - to_url
          - validate_url
          - DirectTo
          - relay

        fuzz:
          - "https://{{redirect}}"

      - part: query
        mode: single
        values:
          - "https?://" # Replace HTTP URLs with alternatives
        fuzz:
          - "https://{{redirect}}"

    stop-at-first-match: true
    matchers-condition: and
    matchers:
      - type: regex
        part: header
        regex:
          - '(?m)^(?:Location\s*?:\s*?)(?:https?:\/\/|\/\/|\/\\\\|\/\\)(?:[a-zA-Z0-9\-_\.@]*)oast\.me\/?(\/|[^.].*)?$' # https://regex101.com/r/idfD2e/1

      - type: status
        status:
          - 301
          - 302
          - 307
# digest: 4b0a00483046022100a79bb24814ebb6fce46310bc6ca43f0a735205eccf07838a37f372e8956cfdbf022100f2fa25d75d359997833b4406ac5acadce14328707f8b2e1896024e3c7cc7bb2a:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_open-redirect-open-redirect-detection.yaml`](../../pocs/2025/2025_open-redirect-open-redirect-detection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/dast/vulnerabilities/redirect/open-redirect.yaml
- https://owasp.org/www-community/attacks/open_redirect
- https://learn.snyk.io/lesson/open-redirect/
- https://medium.com/@360Security/hunting-for-open-redirect-vulnerabilities-a-beginner-to-expert-guide-c33dd1ac1875
- https://cwe.mitre.org/data/definitions/601.html
- https://github.com/0xKayala/OpenRedirector
- https://www.stackhawk.com/blog/what-is-open-redirect/
- https://www.fastly.com/blog/open-redirects-real-world-abuse-and-recommendations
- https://brightsec.com/blog/open-redirect-vulnerabilities/
- https://hackviser.com/tactics/pentesting/web/open-redirect
- https://portswigger.net/kb/issues/00500100_open-redirection-reflected
- https://www.invicti.com/web-vulnerability-scanner/vulnerabilities/open-redirection
- https://github.com/topics/open-redirect
