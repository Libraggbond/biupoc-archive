---
title: 'file-missing-nginx-xss-protection: Missing Nginx XSS Protection'
cve: ''
severity: 高危
type: ''
vendor: f5
product: Nginx
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/nginx/file-missing-nginx-xss-protection.yaml
biupoc_url: https://poc.biu.life/ti/Lz4I7CiK8pJpFZtcADE875gnlAiri8H18a22w9htPoJlZdlt3CJitgT_ANxVS7TM5SvfE148fiRS3whXsouQE-DGID7nfypjVg
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.7
- https://nuclei-templates.com/vulnerability/dast/
- https://github.com/projectdiscovery/nuclei-templates
- https://forum.cloudron.io/topic/15370/remove-deprecated-x-xss-protection-header-from-the-nginx-config
- https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-XSS-Protection
- https://www.ibm.com/docs/en/hats/10.0.0?topic=considerations-issue-missing-xss-protection-header
- https://stackoverflow.com/questions/63500506/how-to-set-security-headers-in-nginx-conf
- https://www.invicti.com/blog/web-security/missing-http-security-headers
- https://www.tenable.com/audits/items/CIS_NGINX_Level_1_Webserver_v1.0.0.audit:50721e682bbd094611786944370e6ad2
- https://www.keycdn.com/blog/x-xss-protection
---

# file-missing-nginx-xss-protection: Missing Nginx XSS Protection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Lz4I7CiK8pJpFZtcADE875gnlAiri8H18a22w9htPoJlZdlt3CJitgT_ANxVS7TM5SvfE148fiRS3whXsouQE-DGID7nfypjVg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Nginx
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensures that XSS protection is enabled in Nginx by checking for the 'X-XSS-Protection' header.

## PoC

```yaml
id: file-missing-nginx-xss-protection

info:
  name: Missing Nginx XSS Protection
  author: pussycat0x
  severity: high
  description: |
    Ensures that XSS protection is enabled in Nginx by checking for the 'X-XSS-Protection' header.
  reference:
    - https://wiki.devsecopsguides.com/docs/checklists/nginx/
    - https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/X-XSS-Protection
  metadata:
    verified: true
  tags: audit,file,nginx,hardening

file:
  - extensions:
      - conf

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "http"
          - "events"
        condition: and

      - type: word
        words:
          - 'add_header X-XSS-Protection'
          - 'mode=block'
        condition: and
        negative: true
# digest: 4a0a0047304502203fd4524eeb1648448330a15368b0b044eacc605b736f50597020491cf5537ab80221009089e89873ef07800646393299c6ceaaae76b666097ce8106a4ba804ce271907:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_file-missing-nginx-xss-protection-missing-nginx-xss-protection.yaml`](../../pocs/2025/2025_file-missing-nginx-xss-protection-missing-nginx-xss-protection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/nginx/file-missing-nginx-xss-protection.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.7
- https://nuclei-templates.com/vulnerability/dast/
- https://github.com/projectdiscovery/nuclei-templates
- https://forum.cloudron.io/topic/15370/remove-deprecated-x-xss-protection-header-from-the-nginx-config
- https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-XSS-Protection
- https://www.ibm.com/docs/en/hats/10.0.0?topic=considerations-issue-missing-xss-protection-header
- https://stackoverflow.com/questions/63500506/how-to-set-security-headers-in-nginx-conf
- https://www.invicti.com/blog/web-security/missing-http-security-headers
- https://www.tenable.com/audits/items/CIS_NGINX_Level_1_Webserver_v1.0.0.audit:50721e682bbd094611786944370e6ad2
- https://www.keycdn.com/blog/x-xss-protection
