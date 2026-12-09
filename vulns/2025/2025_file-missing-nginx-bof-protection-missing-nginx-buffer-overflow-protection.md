---
title: 'file-missing-nginx-bof-protection: Missing Nginx Buffer Overflow Protection'
cve: ''
severity: 中危
type: ''
vendor: f5
product: nginx
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/nginx/file-missing-nginx-bof-protection.yaml
biupoc_url: https://poc.biu.life/ti/50D0a-IYfVsW5jTMB2Etmp2Cs_Cz2uMl1I4_YJ6V4O09pJQCr2jsUBsiEwvpm9wN7L-S6KSL25VUApFDcmeOpvC2zTW8XUfLhO8mYJvfBrJ1XmWsjw
references:
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.7
- https://nuclei-templates.com/vulnerability/dast/
- https://github.com/projectdiscovery/nuclei-templates
- https://www.sangfor.com/farsight-labs-threat-intelligence/cybersecurity/nginx-buffer-overflow-cve-2026-27654
- https://my.f5.com/manage/s/article/K000160382
- https://nvd.nist.gov/vuln/detail/CVE-2026-27654
- https://nginx.org/en/security_advisories.html
---

# file-missing-nginx-bof-protection: Missing Nginx Buffer Overflow Protection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/50D0a-IYfVsW5jTMB2Etmp2Cs_Cz2uMl1I4_YJ6V4O09pJQCr2jsUBsiEwvpm9wN7L-S6KSL25VUApFDcmeOpvC2zTW8XUfLhO8mYJvfBrJ1XmWsjw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：nginx
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensures that buffer overflow protection is properly configured in Nginx to prevent large request attacks.

## PoC

```yaml
id: file-missing-nginx-bof-protection

info:
  name: Missing Nginx Buffer Overflow Protection
  author: pussycat0x
  severity: medium
  description: |
    Ensures that buffer overflow protection is properly configured in Nginx to prevent large request attacks.
  reference:
    - https://wiki.devsecopsguides.com/docs/checklists/nginx/
    - https://nginx.org/en/docs/http/ngx_http_proxy_module.html
  metadata:
    verified: true
  tags: nginx,file,audit,hardening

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
          - "proxy_buffer_size"
          - "proxy_buffers"
          - "proxy_busy_buffers_size"
        condition: and
        negative: true
# digest: 4a0a00473045022036b0373d4799a54a494ead2953d156482fa9ae4fed41994f52af845fe83cc5e4022100d513a233c8599f369882cdfcce51bdf7e2810016cb237fe8e194753f4e2cef54:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_file-missing-nginx-bof-protection-missing-nginx-buffer-overflow-protection.yaml`](../../pocs/2025/2025_file-missing-nginx-bof-protection-missing-nginx-buffer-overflow-protection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/nginx/file-missing-nginx-bof-protection.yaml
- https://newreleases.io/project/github/projectdiscovery/nuclei-templates/release/v10.1.7
- https://nuclei-templates.com/vulnerability/dast/
- https://github.com/projectdiscovery/nuclei-templates
- https://www.sangfor.com/farsight-labs-threat-intelligence/cybersecurity/nginx-buffer-overflow-cve-2026-27654
- https://my.f5.com/manage/s/article/K000160382
- https://nvd.nist.gov/vuln/detail/CVE-2026-27654
- https://nginx.org/en/security_advisories.html
