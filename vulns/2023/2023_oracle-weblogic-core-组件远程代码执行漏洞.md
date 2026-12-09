---
title: Oracle WebLogic Core 组件远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: oracle
product: Oracle
published: '2023-10-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/l-n8PURorBPmL6zallnto2kSBQ7KfIeNOSb6W3OjspDq-S-GwbE5En7IejrWEchnJTxpG3REkCQqcqqgJtoV7sS6mPP_ZuA472f42XLD
references:
- https://avd.aliyun.com/detail?id=AVD-2026-34292
- https://www.secrss.com/articles/51214
- https://nti.nsfocus.com/api/v2/report/pdf/?file=Oracle_WebLogic_Server_Remote_Code_Execution_And_Denial_Of_Service_Vulnerability_Announcement_20250122.pdf
- https://www.cnblogs.com/liliyuanshangcao/p/13962160.html
- https://forum.90sec.com/t/topic/1412
- https://cloud.tencent.com/developer/article/2168626
- https://nic.bfa.edu.cn/__local/6/52/74/A489E2E8661326FA2EF1369B03A_866E5A3E_DD1BF.pdf
- https://www.qztc.edu.cn/wlzx/2020/0119/c5889a240694/page.htm
- https://blog.nsfocus.net/weblogic-0715/
- https://ti.qianxin.com/uploads/2018/04/28/3083121dd248bbb53867677ccb2574fd.pdf
- https://www.oracle.com/security-alerts/alert-cve-2020-14750.html
- https://nvd.nist.gov/vuln/detail/cve-2020-14882
- https://nsfocusglobal.com/oracle-weblogic-server-remote-code-execution-and-denial-of-service-vulnerability-cve-2025-21535-cve-2025-21549/
- https://vuldb.com/zh/vuln/271748
- https://www.sentinelone.com/vulnerability-database/cve-2025-21535/
- https://cloud.projectdiscovery.io/library/CVE-2020-2883
- https://www.njucm.edu.cn/its/2023/0605/c4052a113740/page.htm
- https://vuldb.com/zh/?id.271743
- https://www.anquanke.com/post/id/287753
- https://stack.watch/vuln/CVE-2026-34292/
---

# Oracle WebLogic Core 组件远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/l-n8PURorBPmL6zallnto2kSBQ7KfIeNOSb6W3OjspDq-S-GwbE5En7IejrWEchnJTxpG3REkCQqcqqgJtoV7sS6mPP_ZuA472f42XLD) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Oracle
- **收录日期**：2023-10-18
- **PoC 状态**：Not yet public

## 描述

Oracle Fusion Middleware 的 Oracle WebLogic Server 12.2.1.4.0 版本和 14.1.1.0.0 版本存在安全漏洞，该漏洞源于允许未经身份验证的攻击者通过 T3、IIOP 进行网络访问来破坏 Oracle WebLogic Server。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2026-34292
- https://www.secrss.com/articles/51214
- https://nti.nsfocus.com/api/v2/report/pdf/?file=Oracle_WebLogic_Server_Remote_Code_Execution_And_Denial_Of_Service_Vulnerability_Announcement_20250122.pdf
- https://www.cnblogs.com/liliyuanshangcao/p/13962160.html
- https://forum.90sec.com/t/topic/1412
- https://cloud.tencent.com/developer/article/2168626
- https://nic.bfa.edu.cn/__local/6/52/74/A489E2E8661326FA2EF1369B03A_866E5A3E_DD1BF.pdf
- https://www.qztc.edu.cn/wlzx/2020/0119/c5889a240694/page.htm
- https://blog.nsfocus.net/weblogic-0715/
- https://ti.qianxin.com/uploads/2018/04/28/3083121dd248bbb53867677ccb2574fd.pdf
- https://www.oracle.com/security-alerts/alert-cve-2020-14750.html
- https://nvd.nist.gov/vuln/detail/cve-2020-14882
- https://nsfocusglobal.com/oracle-weblogic-server-remote-code-execution-and-denial-of-service-vulnerability-cve-2025-21535-cve-2025-21549/
- https://vuldb.com/zh/vuln/271748
- https://www.sentinelone.com/vulnerability-database/cve-2025-21535/
- https://cloud.projectdiscovery.io/library/CVE-2020-2883
- https://www.njucm.edu.cn/its/2023/0605/c4052a113740/page.htm
- https://vuldb.com/zh/?id.271743
- https://www.anquanke.com/post/id/287753
- https://stack.watch/vuln/CVE-2026-34292/
