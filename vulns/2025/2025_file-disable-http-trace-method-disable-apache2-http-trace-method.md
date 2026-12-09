---
title: 'file-disable-http-trace-method: Disable Apache2 HTTP TRACE Method'
cve: ''
severity: 高危
type: ''
vendor: ''
product: Aapache2
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/apache/file-disable-http-trace-method.yaml
biupoc_url: https://poc.biu.life/ti/6SVll_atcFmRJGCVZx4FYVgc63QX7KmTMugytwVNvXX9pOaQvrw85Ex1Dkp9W4UMslLdZJCdJfL0xVXtwUNGgURxY_UT-vgWMi52f-Ss5FU
references:
- https://stackoverflow.com/questions/10673306/disable-track-and-trace-in-apache
- https://superuser.com/questions/655446/apache-2-0-disabling-the-http-trace-and-track-methods
- https://techdocs.broadcom.com/us/en/vmware-cis/aria/aria-operations/8-18/vrealize-operations-manager-security-guide-8-18/virtual-application-installation-ovf-secure-configuration/apache-configuration/disable-the-trace-method-for-the-apache2-server.html
- https://perishablepress.com/disable-trace-and-track-for-better-security/
- https://serverfault.com/questions/196864/disable-http-methods-in-apache
- https://megamorf.gitlab.io/2019/09/08/globally-disable-the-http-trace-method-on-your-web-server/
- https://www.ucartz.com/clients/knowledgebase/245/Disable-TRACE-or-TRACK-method-in-Apache-web-server.html
- https://forum.eset.com/topic/35589-apache-http-proxy-245425-how-to-disable-tracetrack/
- https://www.linuxquestions.org/questions/linux-server-73/disabling-http-trace-method-in-apache-623907/
- https://abineshm.medium.com/http-trace-method-vulnerability-and-fixing-84355335c338
- https://nowherelan.com/2018/12/28/disable-trace-http-request-in-apache/
- https://www.geeksforgeeks.org/web-tech/how-to-disable-http-methods-in-apache/
- https://httpd.apache.org/docs/2.4/mod/core.html#traceenable
---

# file-disable-http-trace-method: Disable Apache2 HTTP TRACE Method

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6SVll_atcFmRJGCVZx4FYVgc63QX7KmTMugytwVNvXX9pOaQvrw85Ex1Dkp9W4UMslLdZJCdJfL0xVXtwUNGgURxY_UT-vgWMi52f-Ss5FU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Aapache2
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

The HTTP TRACE method should be disabled to prevent Cross-Site Tracing (XST) attacks.

## PoC

```yaml
id: file-disable-http-trace-method

info:
  name: Disable Apache2 HTTP TRACE Method
  author: pussycat0x
  severity: high
  description: |
    The HTTP TRACE method should be disabled to prevent Cross-Site Tracing (XST) attacks.
  remediation: |
    Add 'TraceEnable Off' in the Apache configuration file and restart the service.
  reference:
    - https://httpd.apache.org/docs/2.4/mod/core.html#traceenable
  metadata:
    verified: true
  tags: audit,config,file,apache,hardening

file:
  - extensions:
      - conf

    matchers-condition: and
    matchers:
      - type: word
        words:
          - "<Directory"
          - "<FilesMatch"
        condition: and

      - type: word
        words:
          - "TraceEnable On"
          - "<IfModule mod_core.c>"
        condition: and
        negative: true
# digest: 4a0a004730450221008c842e49c2a92d3ba5eea4686c3825c57fff34411e2aab1055eae3598efbac5e022027fbc59986fc1a022bcd7a05bca6ccef29c069315c23320aa9c52127eedfeff5:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_file-disable-http-trace-method-disable-apache2-http-trace-method.yaml`](../../pocs/2025/2025_file-disable-http-trace-method-disable-apache2-http-trace-method.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/file/audit/apache/file-disable-http-trace-method.yaml
- https://stackoverflow.com/questions/10673306/disable-track-and-trace-in-apache
- https://superuser.com/questions/655446/apache-2-0-disabling-the-http-trace-and-track-methods
- https://techdocs.broadcom.com/us/en/vmware-cis/aria/aria-operations/8-18/vrealize-operations-manager-security-guide-8-18/virtual-application-installation-ovf-secure-configuration/apache-configuration/disable-the-trace-method-for-the-apache2-server.html
- https://perishablepress.com/disable-trace-and-track-for-better-security/
- https://serverfault.com/questions/196864/disable-http-methods-in-apache
- https://megamorf.gitlab.io/2019/09/08/globally-disable-the-http-trace-method-on-your-web-server/
- https://www.ucartz.com/clients/knowledgebase/245/Disable-TRACE-or-TRACK-method-in-Apache-web-server.html
- https://forum.eset.com/topic/35589-apache-http-proxy-245425-how-to-disable-tracetrack/
- https://www.linuxquestions.org/questions/linux-server-73/disabling-http-trace-method-in-apache-623907/
- https://abineshm.medium.com/http-trace-method-vulnerability-and-fixing-84355335c338
- https://nowherelan.com/2018/12/28/disable-trace-http-request-in-apache/
- https://www.geeksforgeeks.org/web-tech/how-to-disable-http-methods-in-apache/
- https://httpd.apache.org/docs/2.4/mod/core.html#traceenable
