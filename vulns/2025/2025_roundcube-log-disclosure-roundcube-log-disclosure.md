---
title: 'roundcube-log-disclosure: Roundcube Log Disclosure'
cve: ''
severity: 中危
type: ''
vendor: ''
product: roundcube
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/roundcube-log-disclosure.yaml
biupoc_url: https://poc.biu.life/ti/xbGpK4tDWMo7gQPVKHani6theYqk43w7FxTCE4fqai55Pg_gIhjeknUl97AregiMFR4Gu5PW9ipc44yv
references:
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/roundcube-log-disclosure.yaml
- https://s4e.io/tools/roundcube-log-exposure-scanner
- https://www.exploit-db.com/exploits/49510
- https://github.com/roundcube/roundcubemail/issues/6026
- https://www.rapid7.com/db/modules/auxiliary/gather/roundcube_auth_file_read/
- https://github.com/roundcube/roundcubemail/issues/8851
- https://www.cybersecurity-help.cz/vdb/SB2017111007
- https://projectdiscovery.io/blog/nuclei-templates-april-2026
- https://www.hyhforever.top/posts/2025/07/htb-outbound/
- https://nquangit.io.vn/post/htb/machines/outbound/
---

# roundcube-log-disclosure: Roundcube Log Disclosure

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xbGpK4tDWMo7gQPVKHani6theYqk43w7FxTCE4fqai55Pg_gIhjeknUl97AregiMFR4Gu5PW9ipc44yv) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：roundcube
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Roundcube Log file was disclosed.

## PoC

```yaml
id: roundcube-log-disclosure

info:
  name: Roundcube Log Disclosure
  author: dhiyaneshDk,kazet
  severity: medium
  description: Roundcube Log file was disclosed.
  reference:
    - https://github.com/detectify/ugly-duckling/blob/master/modules/crowdsourced/roundcube-log-disclosure.json
  metadata:
    max-request: 16
  tags: exposure,logs,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/{{roundcube_path}}"

    payloads:
      roundcube_path:
        - roundcube/logs/sendmail
        - roundcube/logs/sendmail.log
        - roundcube/logs/errors.log
        - roundcube/logs/errors
        - webmail/logs/sendmail
        - webmail/logs/sendmail.log
        - webmail/logs/errors.log
        - webmail/logs/errors
        - mail/logs/sendmail
        - mail/logs/sendmail.log
        - mail/logs/errors.log
        - mail/logs/errors
        - logs/sendmail
        - logs/sendmail.log
        - logs/errors.log
        - logs/errors
    max-size: 1000

    matchers-condition: and
    matchers:
      - type: word
        part: body
        words:
          - "IMAP Error:"
          - "Message for"
          - "DB Error:"
          - "PHP Error:"
          - "PHP Warning:"
        condition: or

      - type: status
        status:
          - 200

    extractors:
      - type: dsl
        dsl:
          - content_length
# digest: 4a0a00473045022037525d105aaadfd43620a0da12bd29546262e9c975978f21f988be7c4958a601022100a037e8a64ee8e09058b8fdcd3b8ca7ca581ed61fb57143fc1dca021834782959:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_roundcube-log-disclosure-roundcube-log-disclosure.yaml`](../../pocs/2025/2025_roundcube-log-disclosure-roundcube-log-disclosure.yaml)


## 参考链接

- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/exposures/logs/roundcube-log-disclosure.yaml
- https://s4e.io/tools/roundcube-log-exposure-scanner
- https://www.exploit-db.com/exploits/49510
- https://github.com/roundcube/roundcubemail/issues/6026
- https://www.rapid7.com/db/modules/auxiliary/gather/roundcube_auth_file_read/
- https://github.com/roundcube/roundcubemail/issues/8851
- https://www.cybersecurity-help.cz/vdb/SB2017111007
- https://projectdiscovery.io/blog/nuclei-templates-april-2026
- https://www.hyhforever.top/posts/2025/07/htb-outbound/
- https://nquangit.io.vn/post/htb/machines/outbound/
