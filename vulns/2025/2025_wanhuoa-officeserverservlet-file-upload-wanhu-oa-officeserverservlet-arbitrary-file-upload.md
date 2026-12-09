---
title: 'wanhuoa-officeserverservlet-file-upload: Wanhu OA OfficeServerServlet - Arbitrary File Upload'
cve: ''
severity: 高危
type: ''
vendor: 万户
product: Wanhu OA OfficeServerServlet
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/wanhu/wanhuoa-officeserverservlet-file-upload.yaml
biupoc_url: https://poc.biu.life/ti/dDAOaB5NJ-Rw3AOcLpL9nttVlkZqsIFr0tcHkNEl7Fkd68JRrmeplITISKrum6UcilMUNt-nR-_6WAX-_IMQk11VgrRUEvpmUlOcbLzxo1YHAzdk0UYTqoTsHw02nkTPbg4
references:
- https://s4e.io/tools/wanhu-oa-arbitrary-file-upload
- https://github.com/SleepingBag945/dddd
- https://github.com/SleepingBag945/dddd/blob/main/Update.md
- https://mygit.osfipin.com/release/121573780
- https://www.exploit-db.com/exploits/52490
---

# wanhuoa-officeserverservlet-file-upload: Wanhu OA OfficeServerServlet - Arbitrary File Upload

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dDAOaB5NJ-Rw3AOcLpL9nttVlkZqsIFr0tcHkNEl7Fkd68JRrmeplITISKrum6UcilMUNt-nR-_6WAX-_IMQk11VgrRUEvpmUlOcbLzxo1YHAzdk0UYTqoTsHw02nkTPbg4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Wanhu OA OfficeServerServlet
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Wanhu OA officeserverservlet file upload vulnerability

## PoC

```yaml
id: wanhuoa-officeserverservlet-file-upload

info:
  name: Wanhu OA OfficeServerServlet - Arbitrary File Upload
  author: SleepingBag945
  severity: critical
  description: Wanhu OA officeserverservlet file upload vulnerability
  reference:
    - https://github.com/onMey/WH/blob/main/poc.py
    - http://wiki.peiqi.tech/wiki/oa/%E4%B8%87%E6%88%B7OA/%E4%B8%87%E6%88%B7OA%20OfficeServer.jsp%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.html
  metadata:
    verified: true
    max-request: 1
    fofa-query: app="万户网络-ezOFFICE"
  tags: wanhu,oa,officeserver,fileupload,intrusive,vuln

http:
  - method: GET
    path:
      - "{{BaseURL}}/defaultroot/officeserverservlet"

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "DBSTEP V3.0"
          - "Post"
        condition: and

      - type: status
        status:
          - 200
# digest: 4a0a004730450221009d4dd57a9549205ef843b58ff0ab2a7b3c1cd1328e4441af5b733b07a2c723c602200ed2f26c4bf25d5cbd7c65a2d958d56f65b8862ce9ce46e201f4b981b109a7dd:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_wanhuoa-officeserverservlet-file-upload-wanhu-oa-officeserverservlet-arbitrary-file-upload.yaml`](../../pocs/2025/2025_wanhuoa-officeserverservlet-file-upload-wanhu-oa-officeserverservlet-arbitrary-file-upload.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/wanhu/wanhuoa-officeserverservlet-file-upload.yaml
- https://s4e.io/tools/wanhu-oa-arbitrary-file-upload
- https://github.com/SleepingBag945/dddd
- https://github.com/SleepingBag945/dddd/blob/main/Update.md
- https://mygit.osfipin.com/release/121573780
- https://www.exploit-db.com/exploits/52490
