---
title: Apache Superset 身份验证绕过漏洞
cve: ''
severity: 高危
type: ''
vendor: apache
product: Apache Superset
published: '2024-02-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fGd4xBDk2j9_OZyteCwGDubTuOtGpQ2ZWAPRCO6OXBcgQG2n4owe78MxgdV0TvY3goW0-Fna91S_A0tHLA1dhSVtZg
references:
- https://www.cnblogs.com/hetianlab/p/17493495.html
- https://github.com/Threekiii/Awesome-POC/blob/master/Web%E5%BA%94%E7%94%A8%E6%BC%8F%E6%B4%9E/Apache%20Superset%20%E7%A1%AC%E7%BC%96%E7%A0%81%20JWT%20%E5%AF%86%E9%92%A5%E5%AF%BC%E8%87%B4%E8%AE%A4%E8%AF%81%E7%BB%95%E8%BF%87%E6%BC%8F%E6%B4%9E%20CVE-2023-27524.md
- https://www.h3c.com/cn/d_202305/1844458_30003_0.htm
- https://sites.lynu.edu.cn/xxhzx/info/1165/1297.htm
- https://blog.nsfocus.net/apache-supersetcve-2023-27524/
- https://www.huaweicloud.com/notice/2022/20230427180653163.html
- https://cloud.tencent.com/developer/article/2315010
- https://www.aqtd.com/nd.jsp?id=3899
- https://zhuanlan.zhihu.com/p/627654555
- https://www.njucm.edu.cn/its/2023/0524/c4052a113260/page.htm
- https://cert.360.cn/warning/detail?id=6448f2f622fb511ce8a14afe
- https://blog.csdn.net/xiayu729100940/article/details/135533031
- https://www.ctfiot.com/154123.html
- https://github.com/vulhub/vulhub/blob/master/superset/CVE-2023-37941/README.zh-cn.md
- https://www.vicarius.io/vsociety/posts/cve-2023-27524-authentication-bypass-in-apache-superset
- https://avd.aliyun.com/detail?id=AVD-2024-34693
- https://www.anquanke.com/post/id/302602
- https://www.horizon3.ai/attack-research/disclosures/cve-2023-27524-insecure-default-configuration-in-apache-superset-leads-to-remote-code-execution/
- https://nvd.nist.gov/vuln/detail/cve-2023-27524
- https://github.com/horizon3ai/CVE-2023-27524
- https://www.exploit-db.com/exploits/51447
- https://horizon3.ai/attack-research/disclosures/cve-2023-27524-insecure-default-configuration-in-apache-superset-leads-to-remote-code-execution/
- https://csirt.divd.nl/cases/DIVD-2023-00026/
- https://packetstormsecurity.com/files/172522/Apache-Superset-2.0.0-Authentication-Bypass.html
- https://www.rapid7.com/db/vulnerabilities/apache-superset-cve-2023-27524/
- https://www.cybrary.it/course/cve-series-authentication-bypass-in-apache-superset-cve-2023-27524
- https://superset.apache.org/admin-docs/security/cves/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cves/2023/CVE-2023-27524.yaml
- https://superset.apache.org/admin-docs/security/
---

# Apache Superset 身份验证绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fGd4xBDk2j9_OZyteCwGDubTuOtGpQ2ZWAPRCO6OXBcgQG2n4owe78MxgdV0TvY3goW0-Fna91S_A0tHLA1dhSVtZg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **影响产品**：Apache Superset
- **收录日期**：2024-02-07
- **PoC 状态**：Not yet public

## 描述

No description available.

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/hetianlab/p/17493495.html
- https://github.com/Threekiii/Awesome-POC/blob/master/Web%E5%BA%94%E7%94%A8%E6%BC%8F%E6%B4%9E/Apache%20Superset%20%E7%A1%AC%E7%BC%96%E7%A0%81%20JWT%20%E5%AF%86%E9%92%A5%E5%AF%BC%E8%87%B4%E8%AE%A4%E8%AF%81%E7%BB%95%E8%BF%87%E6%BC%8F%E6%B4%9E%20CVE-2023-27524.md
- https://www.h3c.com/cn/d_202305/1844458_30003_0.htm
- https://sites.lynu.edu.cn/xxhzx/info/1165/1297.htm
- https://blog.nsfocus.net/apache-supersetcve-2023-27524/
- https://www.huaweicloud.com/notice/2022/20230427180653163.html
- https://cloud.tencent.com/developer/article/2315010
- https://www.aqtd.com/nd.jsp?id=3899
- https://zhuanlan.zhihu.com/p/627654555
- https://www.njucm.edu.cn/its/2023/0524/c4052a113260/page.htm
- https://cert.360.cn/warning/detail?id=6448f2f622fb511ce8a14afe
- https://blog.csdn.net/xiayu729100940/article/details/135533031
- https://www.ctfiot.com/154123.html
- https://github.com/vulhub/vulhub/blob/master/superset/CVE-2023-37941/README.zh-cn.md
- https://www.vicarius.io/vsociety/posts/cve-2023-27524-authentication-bypass-in-apache-superset
- https://avd.aliyun.com/detail?id=AVD-2024-34693
- https://www.anquanke.com/post/id/302602
- https://www.horizon3.ai/attack-research/disclosures/cve-2023-27524-insecure-default-configuration-in-apache-superset-leads-to-remote-code-execution/
- https://nvd.nist.gov/vuln/detail/cve-2023-27524
- https://github.com/horizon3ai/CVE-2023-27524
- https://www.exploit-db.com/exploits/51447
- https://horizon3.ai/attack-research/disclosures/cve-2023-27524-insecure-default-configuration-in-apache-superset-leads-to-remote-code-execution/
- https://csirt.divd.nl/cases/DIVD-2023-00026/
- https://packetstormsecurity.com/files/172522/Apache-Superset-2.0.0-Authentication-Bypass.html
- https://www.rapid7.com/db/vulnerabilities/apache-superset-cve-2023-27524/
- https://www.cybrary.it/course/cve-series-authentication-bypass-in-apache-superset-cve-2023-27524
- https://superset.apache.org/admin-docs/security/cves/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cves/2023/CVE-2023-27524.yaml
- https://superset.apache.org/admin-docs/security/
