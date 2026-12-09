---
title: Oracle WebLogic Console HTTP 协议远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: oracle
product: Oracle
published: '2020-10-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4qr-ZyGOXYmNDRyUrSvL3DB3ul8DwKTSj4Qsskvgl9toluiW5wcsndH1ETsQlUyWBoWJSCTnHPUvXhA0TqCwq2PePYfNuckapChUnQnntSoZoplX
references:
- https://www.cnblogs.com/backlion/p/13951858.html
- https://www.tencentcloud.com/zh/document/product/627/47898
- https://stack.chaitin.com/vuldb/detail/e9a21443-1376-45ed-992b-1e2d6cb0c958
- https://it.ruc.edu.cn/wlaq/ace361e0d9314eed8221f6b1b242ee89.htm
- https://blog.csdn.net/hackzkaq/article/details/113878055
- https://www.anquanke.com/post/id/221020
- https://www.cnblogs.com/liliyuanshangcao/p/13962160.html
- https://zgao.top/cve-2020-14882-3-weblogic-console-%E6%9C%AA%E6%8E%88%E6%9D%83%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/
- https://nvd.nist.gov/vuln/detail/cve-2020-14882
- https://www.oracle.com/security-alerts/alert-cve-2020-14750.html
- https://testbnull.medium.com/weblogic-rce-by-only-one-get-request-cve-2020-14882-analysis-6e4b09981dbf
- https://www.rapid7.com/blog/post/2020/10/29/oracle-weblogic-unauthenticated-complete-takeover-cve-2020-14882-what-you-need-to-know/
---

# Oracle WebLogic Console HTTP 协议远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4qr-ZyGOXYmNDRyUrSvL3DB3ul8DwKTSj4Qsskvgl9toluiW5wcsndH1ETsQlUyWBoWJSCTnHPUvXhA0TqCwq2PePYfNuckapChUnQnntSoZoplX) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Oracle
- **收录日期**：2020-10-21
- **PoC 状态**：Not yet public

## 描述

Oracle Fusion Middleware 的 Oracle WebLogic Server 产品（组件：控制台）中存在漏洞。受影响的受支持版本为 10.3.6.0.0、12.1.3.0.0、12.2.1.3.0、12.2.1.4.0 和 14.1.1.0.0。易于利用的漏洞允许未经身份验证的攻击者通过 HTTP 进行网络访问来危害 Oracle WebLogic Server。成功攻击此漏洞可能会导致 Oracle WebLogic Server 被接管。 CVSS 3.1 基本分数 9.8（机密性、完整性和可用性影响）。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/backlion/p/13951858.html
- https://www.tencentcloud.com/zh/document/product/627/47898
- https://stack.chaitin.com/vuldb/detail/e9a21443-1376-45ed-992b-1e2d6cb0c958
- https://it.ruc.edu.cn/wlaq/ace361e0d9314eed8221f6b1b242ee89.htm
- https://blog.csdn.net/hackzkaq/article/details/113878055
- https://www.anquanke.com/post/id/221020
- https://www.cnblogs.com/liliyuanshangcao/p/13962160.html
- https://zgao.top/cve-2020-14882-3-weblogic-console-%E6%9C%AA%E6%8E%88%E6%9D%83%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0/
- https://nvd.nist.gov/vuln/detail/cve-2020-14882
- https://www.oracle.com/security-alerts/alert-cve-2020-14750.html
- https://testbnull.medium.com/weblogic-rce-by-only-one-get-request-cve-2020-14882-analysis-6e4b09981dbf
- https://www.rapid7.com/blog/post/2020/10/29/oracle-weblogic-unauthenticated-complete-takeover-cve-2020-14882-what-you-need-to-know/
