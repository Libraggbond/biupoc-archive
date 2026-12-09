---
title: 用友-OA SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友OA
published: '2024-04-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xA_9Ad7D83mK8eQZTt7CM2YjuMYeALyTDURwyPYYlHZ1PX1kp-8e92h-MT1bf5PYDzg
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3approveservlet%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E7%B3%BB%E7%BB%9Fajaxgetborrowdata.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pursue-security/p/17685261.html
- https://zhuanlan.zhihu.com/p/501515796
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3MultiRepChooseAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cloud.tencent.com/developer/article/2443503
- https://www.safedog.cn/news.html?id=4586
- https://www.cnblogs.com/kalixcn/category/2385414.html
- https://mrxn.net/jswz/yonyou-nc-oacoSchedulerEvents-agent-sqli.html
- https://cn-sec.com/archives/2406494.html
- https://www.cnblogs.com/dxp5201/articles/16168204.html
- https://blog.csdn.net/qq_36618918/article/details/137913919
- https://stack.chaitin.com/poc/detail/724
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8+CRM%E7%B3%BB%E7%BB%9Fleadconversion.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.gdust.edu.cn/jszx/wlaq1/xxtb/index.aspx?id=171
- https://www.cnblogs.com/0day-li/p/19007070
- https://cloud.tencent.com/developer/article/2437309
- https://blog.csdn.net/wan___she__pi/article/details/138067455
- https://www.sentinelone.com/vulnerability-database/cve-2026-1179/
- https://radar.offseq.com/threat/cve-2026-1130-sql-injection-in-yonyou-ksoa-f8606018
---

# 用友-OA SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xA_9Ad7D83mK8eQZTt7CM2YjuMYeALyTDURwyPYYlHZ1PX1kp-8e92h-MT1bf5PYDzg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友OA
- **收录日期**：2024-04-18
- **PoC 状态**：Not yet public

## 描述

operOriztion SQL注入同 用友GRP-U8

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3approveservlet%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E7%B3%BB%E7%BB%9Fajaxgetborrowdata.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/pursue-security/p/17685261.html
- https://zhuanlan.zhihu.com/p/501515796
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3MultiRepChooseAction%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cloud.tencent.com/developer/article/2443503
- https://www.safedog.cn/news.html?id=4586
- https://www.cnblogs.com/kalixcn/category/2385414.html
- https://mrxn.net/jswz/yonyou-nc-oacoSchedulerEvents-agent-sqli.html
- https://cn-sec.com/archives/2406494.html
- https://www.cnblogs.com/dxp5201/articles/16168204.html
- https://blog.csdn.net/qq_36618918/article/details/137913919
- https://stack.chaitin.com/poc/detail/724
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8+CRM%E7%B3%BB%E7%BB%9Fleadconversion.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.gdust.edu.cn/jszx/wlaq1/xxtb/index.aspx?id=171
- https://www.cnblogs.com/0day-li/p/19007070
- https://cloud.tencent.com/developer/article/2437309
- https://blog.csdn.net/wan___she__pi/article/details/138067455
- https://www.sentinelone.com/vulnerability-database/cve-2026-1179/
- https://radar.offseq.com/threat/cve-2026-1130-sql-injection-in-yonyou-ksoa-f8606018
