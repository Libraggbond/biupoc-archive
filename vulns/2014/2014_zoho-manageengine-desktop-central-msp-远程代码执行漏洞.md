---
title: ZOHO ManageEngine Desktop Central MSP 远程代码执行漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: Gin
published: '2014-12-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CMm-CT0VAhNgKTRg9YUa0Hwz_V0YNfaPh8F5x8JpObvDPlzg5hsi-Oi3ssx32uTyJIeSfsfaUqqhtRHts6IzBj0AG9MRU9aosAhE-h1rKt0wMHI_Md5-Pww
references:
- https://stack.chaitin.com/vuldb/detail/96e12482-ca8b-4cc7-8604-a74f43d9afe4
- https://avd.aliyun.com/detail?id=AVD-2021-46165
- https://zhuanlan.zhihu.com/p/459421693
- https://www.cnvd.org.cn/flaw/show/CNVD-2022-05446
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cves/2021/CVE-2021-44515.yaml
- https://y4er.com/posts/cve-2020-10189-zoho-manageengine-rce/
- https://www.h3c.com/cn/d_202302/1782228_30003_0.htm
- https://pitstop.manageengine.com/portal/en/community/topic/an-authentication-bypass-vulnerability-identified-and-fixed-in-desktop-central-and-desktop-central-msp
- https://cloud.tencent.com/developer/article/1938438
- https://www.ddpoc.com/DVB-2024-7613.html
- https://hivepro.com/threat-advisory/zoho-manageengine-desktop-central-affected-by-critical-vulnerability/
- https://www.anquanke.com/post/id/200474
- https://digital.nhs.uk/cyber-alerts/2021/cc-3986
- https://www.manageengine.cn/products/desktop-central/remote-code-execution-vulnerability.html
- https://socprime.com/blog/detecting-cve-2021-44515-zero-day-bug-in-zoho-manageengine-desktop-central/
- https://www.sentinelone.com/vulnerability-database/cve-2020-10189/
- https://www.manageengine.com/desktop-management-msp/remote-code-execution-vulnerability.html
- https://arcticwolf.com/resources/blog/new-critical-vulnerability-in-manageengine-desktop-central-and-desktop-central-msp/
- https://www.csoonline.com/article/571727/critical-flaw-in-manageengine-desktop-central-msp-tool-exploited-in-the-wild.html
- https://www.manageengine.com/au/desktop-management-msp/cve-2021-44515-security-advisory.html
- https://nvd.nist.gov/vuln/detail/cve-2021-44757
- https://www.manageengine.com/desktop-management-msp/cve-2021-44757.html
---

# ZOHO ManageEngine Desktop Central MSP 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CMm-CT0VAhNgKTRg9YUa0Hwz_V0YNfaPh8F5x8JpObvDPlzg5hsi-Oi3ssx32uTyJIeSfsfaUqqhtRHts6IzBj0AG9MRU9aosAhE-h1rKt0wMHI_Md5-Pww) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Gin
- **收录日期**：2014-12-17
- **PoC 状态**：Not yet public

## 描述

ZOHO ManageEngine Desktop Central MSP是美国卓豪（ZOHO）公司的一套面向MSP（管理服务提供商）的桌面机及移动设备管理软件。该软件可帮助MSP远程管理客户网络中的桌面机、服务器以及移动设备，并为各种规模的企业提供差异化的管理服务。 ZOHO ManageEngine Desktop Central MSP 90075之前版本的NativeAppServlet中存在安全漏洞。远程攻击者可借助特制的JSON对象利用该漏洞执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/96e12482-ca8b-4cc7-8604-a74f43d9afe4
- https://avd.aliyun.com/detail?id=AVD-2021-46165
- https://zhuanlan.zhihu.com/p/459421693
- https://www.cnvd.org.cn/flaw/show/CNVD-2022-05446
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cves/2021/CVE-2021-44515.yaml
- https://y4er.com/posts/cve-2020-10189-zoho-manageengine-rce/
- https://www.h3c.com/cn/d_202302/1782228_30003_0.htm
- https://pitstop.manageengine.com/portal/en/community/topic/an-authentication-bypass-vulnerability-identified-and-fixed-in-desktop-central-and-desktop-central-msp
- https://cloud.tencent.com/developer/article/1938438
- https://www.ddpoc.com/DVB-2024-7613.html
- https://hivepro.com/threat-advisory/zoho-manageengine-desktop-central-affected-by-critical-vulnerability/
- https://www.anquanke.com/post/id/200474
- https://digital.nhs.uk/cyber-alerts/2021/cc-3986
- https://www.manageengine.cn/products/desktop-central/remote-code-execution-vulnerability.html
- https://socprime.com/blog/detecting-cve-2021-44515-zero-day-bug-in-zoho-manageengine-desktop-central/
- https://www.sentinelone.com/vulnerability-database/cve-2020-10189/
- https://www.manageengine.com/desktop-management-msp/remote-code-execution-vulnerability.html
- https://arcticwolf.com/resources/blog/new-critical-vulnerability-in-manageengine-desktop-central-and-desktop-central-msp/
- https://www.csoonline.com/article/571727/critical-flaw-in-manageengine-desktop-central-msp-tool-exploited-in-the-wild.html
- https://www.manageengine.com/au/desktop-management-msp/cve-2021-44515-security-advisory.html
- https://nvd.nist.gov/vuln/detail/cve-2021-44757
- https://www.manageengine.com/desktop-management-msp/cve-2021-44757.html
