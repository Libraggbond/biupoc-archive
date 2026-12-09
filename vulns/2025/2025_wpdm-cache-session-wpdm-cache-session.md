---
title: 'wpdm-cache-session: Wpdm-Cache Session'
cve: ''
severity: 中危
type: ''
vendor: ''
product: Wpdm Cache Session
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/wordpress/wpdm-cache-session.yaml
biupoc_url: https://poc.biu.life/ti/bszJehL7rE6_dqCbB5NXlFUIjkTWQlpfdfv_vG25ttc0OS7jiUFg-2F-nlIYBIXibWbnUI8
references:
- https://www.wpdownloadmanager.com/support/topic/possible-security-concern-with-wpdm-yara-scan-hits-on-wpdm-cache/
- https://www.wpdownloadmanager.com/support/topic/what-is-the-cache-folder-for-wpdm-cache/
- https://www.flexcil.com/wp-content/uploads/wpdm-cache/
- https://datatables.net/forums/discussion/56861/error-no-such-file-or-directory-when-it-returns-the-table-result
- https://wordpress.org/support/topic/scan-fails-to-start-with-cloudflare-website/
- https://warminstertownship.org/wp-content/uploads/wpdm-cache/session-fbbe31cac715fa69419410551010c32c.txt
- https://www.ohsers.org/wp-content/uploads/wpdm-cache/session-19f911c1a00e6574c4015cda383dd933.txt
- https://cosumaf.org/wp-content/uploads/wpdm-cache/session-99e360770b99a9ed08c0316ea84c3728.txt
---

# wpdm-cache-session: Wpdm-Cache Session

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bszJehL7rE6_dqCbB5NXlFUIjkTWQlpfdfv_vG25ttc0OS7jiUFg-2F-nlIYBIXibWbnUI8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：Wpdm Cache Session
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Leaked session of Wpdm Cache wordpress plugin.

## PoC

```yaml
id: wpdm-cache-session

info:
  name: Wpdm-Cache Session
  author: dhiyaneshDk
  severity: medium
  description: Leaked session of Wpdm Cache wordpress plugin.
  reference:
    - https://www.exploit-db.com/ghdb/7004
  metadata:
    max-request: 1
  tags: wordpress,edb,vuln

http:
  - method: GET
    path:
      - '{{BaseURL}}/wp-content/uploads/wpdm-cache/'

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "Index of /"
          - ".txt"
          - "wpdm-cache"
        condition: and
        part: body

      - type: status
        status:
          - 200
# digest: 4a0a00473045022100d441aa915d512a7f5f8d120dee975274f9f39c61b124726d0f8296e5612f82e702206c59fd25263b3e257e37f35487993df83018c7694d5d13c7bc0fac5a6e3766ac:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_wpdm-cache-session-wpdm-cache-session.yaml`](../../pocs/2025/2025_wpdm-cache-session-wpdm-cache-session.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/wordpress/wpdm-cache-session.yaml
- https://www.wpdownloadmanager.com/support/topic/possible-security-concern-with-wpdm-yara-scan-hits-on-wpdm-cache/
- https://www.wpdownloadmanager.com/support/topic/what-is-the-cache-folder-for-wpdm-cache/
- https://www.flexcil.com/wp-content/uploads/wpdm-cache/
- https://datatables.net/forums/discussion/56861/error-no-such-file-or-directory-when-it-returns-the-table-result
- https://wordpress.org/support/topic/scan-fails-to-start-with-cloudflare-website/
- https://warminstertownship.org/wp-content/uploads/wpdm-cache/session-fbbe31cac715fa69419410551010c32c.txt
- https://www.ohsers.org/wp-content/uploads/wpdm-cache/session-19f911c1a00e6574c4015cda383dd933.txt
- https://cosumaf.org/wp-content/uploads/wpdm-cache/session-99e360770b99a9ed08c0316ea84c3728.txt
