---
title: Oracle WebLogic Server远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: oracle
product: Oracle
published: '2021-01-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/KtABIfkzs1NDNocYi86RXAymazuzh73NdRgXhlmVsPEGWQ2q_AsRR0vQTIW4FCkpiezmMPTM2eFOcYLVbDXb2h7W7WVccfyHdg
references:
- https://bbs.chaitin.cn/topic/2492
- https://www.secrss.com/articles/51214
- https://www.gdust.edu.cn/jszx/wlaq1/xxtb/index.aspx?id=172
- https://nsfocusglobal.com/oracle-weblogic-server-remote-code-execution-and-denial-of-service-vulnerability-cve-2025-21535-cve-2025-21549/
- https://www.oracle.com/security-alerts/alert-cve-2020-14750.html
- https://nvd.nist.gov/vuln/detail/cve-2020-14882
- https://www.oracle.com/security-alerts/alert-cve-2019-2725.html
- https://medium.com/@vinayas23913/how-i-identified-and-exploited-an-oracle-weblogic-server-unauthenticated-remote-code-execution-f082fb95b428
- https://www.secevery.com/toBugInfo?id=1813765100419588097
- https://nti.nsfocus.com/api/v2/report/pdf/?file=Oracle_WebLogic_Server_Remote_Code_Execution_And_Denial_Of_Service_Vulnerability_Announcement_20250122.pdf
---

# Oracle WebLogic Server远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KtABIfkzs1NDNocYi86RXAymazuzh73NdRgXhlmVsPEGWQ2q_AsRR0vQTIW4FCkpiezmMPTM2eFOcYLVbDXb2h7W7WVccfyHdg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Oracle
- **收录日期**：2021-01-20
- **PoC 状态**：Not yet public

## 描述

Oracle Fusion Middleware（组件：Web 服务）的 Oracle WebLogic Server 产品中存在漏洞。受影响的受支持版本为 10.3.6.0.0 和 12.1.3.0.0。易于利用的漏洞允许未经身份验证的攻击者通过 HTTP 进行网络访问来危害 Oracle WebLogic Server。成功攻击此漏洞可能会导致 Oracle WebLogic Server 被接管。 CVSS 3.1 基本分数 9.8（机密性、完整性和可用性影响）。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://bbs.chaitin.cn/topic/2492
- https://www.secrss.com/articles/51214
- https://www.gdust.edu.cn/jszx/wlaq1/xxtb/index.aspx?id=172
- https://nsfocusglobal.com/oracle-weblogic-server-remote-code-execution-and-denial-of-service-vulnerability-cve-2025-21535-cve-2025-21549/
- https://www.oracle.com/security-alerts/alert-cve-2020-14750.html
- https://nvd.nist.gov/vuln/detail/cve-2020-14882
- https://www.oracle.com/security-alerts/alert-cve-2019-2725.html
- https://medium.com/@vinayas23913/how-i-identified-and-exploited-an-oracle-weblogic-server-unauthenticated-remote-code-execution-f082fb95b428
- https://www.secevery.com/toBugInfo?id=1813765100419588097
- https://nti.nsfocus.com/api/v2/report/pdf/?file=Oracle_WebLogic_Server_Remote_Code_Execution_And_Denial_Of_Service_Vulnerability_Announcement_20250122.pdf
