---
title: Oracle Weblogic Server T3 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: oracle
product: Oracle
published: '2020-04-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/N9_O4AO32hWUz-eGF5X50Vf87Dn51CgyX2C3boVGG8jahhGCO2ejA-PK3nmeVHk9cfr46UWG-HK3iy0DfuW-o5MNWsS-GR25r6ORQLY
references:
- https://blog.nsfocus.net/oracle-weblogic-servercve-2024-21216-2/
- https://www.secrss.com/articles/51214
- https://www.lmboke.com/archives/weblogic-t3xie-yi-fan-xu-lie-hua-ming-ling-zhi-xing-lou-dong
- https://nic.bfa.edu.cn/__local/6/52/74/A489E2E8661326FA2EF1369B03A_866E5A3E_DD1BF.pdf
- https://wxcbd.ncepu.edu.cn/wlaq/696f3b6541bb4c279d7cef5da948c96d.htm
- https://www.secevery.com/toBugInfo?id=1813765100419588097
- https://wxb.fzu.edu.cn/info/1015/1834.htm
- https://nosec.org/m/share/5081.html
- https://developer.aliyun.com/article/1337265
- https://blog.csdn.net/weixin_58783105/article/details/134902381
- https://nsfocusglobal.com/oracle-weblogic-server-remote-code-execution-vulnerability-cvs-2023-21931-notice/
- https://www.acunetix.com/vulnerabilities/web/oracle-weblogic-remote-code-execution-via-t3/
- https://nvd.nist.gov/vuln/detail/CVE-2023-21839
- https://www.sentinelone.com/vulnerability-database/cve-2020-14644/
- https://www.broadcom.com/support/security-center/protection-bulletin/cve-2024-20931-oracle-weblogic-server-rce-vulnerability
- https://github.com/Threekiii/Awesome-POC/blob/master/%E4%B8%AD%E9%97%B4%E4%BB%B6%E6%BC%8F%E6%B4%9E/Weblogic%20WLS%20Core%20Components%20%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%20CVE-2018-2628.md
---

# Oracle Weblogic Server T3 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/N9_O4AO32hWUz-eGF5X50Vf87Dn51CgyX2C3boVGG8jahhGCO2ejA-PK3nmeVHk9cfr46UWG-HK3iy0DfuW-o5MNWsS-GR25r6ORQLY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Oracle
- **收录日期**：2020-04-15
- **PoC 状态**：Not yet public

## 描述

Oracle Fusion Middleware（组件：Core）的 Oracle WebLogic Server 产品中存在漏洞。受影响的受支持版本为 10.3.6.0.0、12.1.3.0.0、12.2.1.3.0 和 12.2.1.4.0。易于利用的漏洞允许未经身份验证的攻击者通过 IIOP、T3 进行网络访问来破坏 Oracle WebLogic Server。成功攻击此漏洞可能会导致 Oracle WebLogic Server 被接管。CVSS 3.0 基本分数 9.8。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.nsfocus.net/oracle-weblogic-servercve-2024-21216-2/
- https://www.secrss.com/articles/51214
- https://www.lmboke.com/archives/weblogic-t3xie-yi-fan-xu-lie-hua-ming-ling-zhi-xing-lou-dong
- https://nic.bfa.edu.cn/__local/6/52/74/A489E2E8661326FA2EF1369B03A_866E5A3E_DD1BF.pdf
- https://wxcbd.ncepu.edu.cn/wlaq/696f3b6541bb4c279d7cef5da948c96d.htm
- https://www.secevery.com/toBugInfo?id=1813765100419588097
- https://wxb.fzu.edu.cn/info/1015/1834.htm
- https://nosec.org/m/share/5081.html
- https://developer.aliyun.com/article/1337265
- https://blog.csdn.net/weixin_58783105/article/details/134902381
- https://nsfocusglobal.com/oracle-weblogic-server-remote-code-execution-vulnerability-cvs-2023-21931-notice/
- https://www.acunetix.com/vulnerabilities/web/oracle-weblogic-remote-code-execution-via-t3/
- https://nvd.nist.gov/vuln/detail/CVE-2023-21839
- https://www.sentinelone.com/vulnerability-database/cve-2020-14644/
- https://www.broadcom.com/support/security-center/protection-bulletin/cve-2024-20931-oracle-weblogic-server-rce-vulnerability
- https://github.com/Threekiii/Awesome-POC/blob/master/%E4%B8%AD%E9%97%B4%E4%BB%B6%E6%BC%8F%E6%B4%9E/Weblogic%20WLS%20Core%20Components%20%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%20CVE-2018-2628.md
