---
title: Cisco Unified Contact Center Express 任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: cisco
product: Express
published: '2014-04-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/mDQ-AuxE49CPX8ycxvE6Cjl2yBUv5LFYfXr9_hFqtJLreKDrLMLBTYi78v4wfcliYvOf6IqQZu-9HTyvh8zN2ho-DaASujgUsLcBtqR-jlLBF7B63Z1YLg
references:
- https://cve.imfht.com/detail/CVE-2014-2180
- https://www.cisco.com/c/en/us/support/docs/csa/Cisco-SA-20140429-CVE-2014-2180.html
- https://www.cv.ncu.edu.tw/cve-2025-20354/
- https://avd.aliyun.com/detail?id=AVD-2025-20354
- https://www.cnvd.org.cn/flaw/show/CNVD-2026-12681
- https://cve.imfht.com/detail/CVE-2025-20376
- https://juejin.cn/post/7590303618429583395
- https://cloud.tencent.com/developer/article/2611650
- https://www.nsfocus.net/vulndb/131673
- https://www.bleepingcomputer.com/news/security/critical-cisco-uccx-flaw-lets-hackers-run-commands-as-root/
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-cc-unauth-rce-QeN8h7mQ
- https://bst.cisco.com/quickview/bug/CSCwq36645
- https://cve.imfht.com/detail/CVE-2025-20375
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-cuis-file-upload-UhNEtStm
- https://zeropath.com/blog/cve-2025-20354-cisco-uccx-rmi-rce-summary
- https://nvd.nist.gov/vuln/detail/CVE-2025-20354
- https://www.helpnetsecurity.com/2025/11/06/cisco-fixes-critical-uccx-flaws-patch-asap-cve-2025-20358-cve-2025-20354/
- https://www.csoonline.com/article/4086396/cisco-fixes-critical-flaws-in-unified-contact-center-express.html
---

# Cisco Unified Contact Center Express 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mDQ-AuxE49CPX8ycxvE6Cjl2yBUv5LFYfXr9_hFqtJLreKDrLMLBTYi78v4wfcliYvOf6IqQZu-9HTyvh8zN2ho-DaASujgUsLcBtqR-jlLBF7B63Z1YLg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Express
- **收录日期**：2014-04-29
- **PoC 状态**：Not yet public

## 描述

Cisco Unified Contact Center Express（Unified CCX）是美国思科（Cisco）公司的一款统一通信解决方案中的客户关系管理组件。Document Management是其中的一个文档管理应用。 Cisco Unified CCX的Document Management组件中存在安全漏洞，该漏洞源于程序没有正确验证参数。远程攻击者可通过发送特制的HTTP请求利用该漏洞上传任意到任意路径名。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2014-2180
- https://www.cisco.com/c/en/us/support/docs/csa/Cisco-SA-20140429-CVE-2014-2180.html
- https://www.cv.ncu.edu.tw/cve-2025-20354/
- https://avd.aliyun.com/detail?id=AVD-2025-20354
- https://www.cnvd.org.cn/flaw/show/CNVD-2026-12681
- https://cve.imfht.com/detail/CVE-2025-20376
- https://juejin.cn/post/7590303618429583395
- https://cloud.tencent.com/developer/article/2611650
- https://www.nsfocus.net/vulndb/131673
- https://www.bleepingcomputer.com/news/security/critical-cisco-uccx-flaw-lets-hackers-run-commands-as-root/
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-cc-unauth-rce-QeN8h7mQ
- https://bst.cisco.com/quickview/bug/CSCwq36645
- https://cve.imfht.com/detail/CVE-2025-20375
- https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-cuis-file-upload-UhNEtStm
- https://zeropath.com/blog/cve-2025-20354-cisco-uccx-rmi-rce-summary
- https://nvd.nist.gov/vuln/detail/CVE-2025-20354
- https://www.helpnetsecurity.com/2025/11/06/cisco-fixes-critical-uccx-flaws-patch-asap-cve-2025-20358-cve-2025-20354/
- https://www.csoonline.com/article/4086396/cisco-fixes-critical-flaws-in-unified-contact-center-express.html
