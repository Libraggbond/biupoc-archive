---
title: Microsoft Excel错误记录解析远程代码执行漏洞
cve: ''
severity: 严重
type: 缓冲区溢出
vendor: microsoft
product: Microsoft Excel
published: '2011-06-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/iT6xk6llbnR7e7E7kx_pIRInxqdwtczGvLRvd1INqGxZNO3a9eoOiBKQhPoZ1SQk1UuEHBI49YlDFujQlyQy4IRKbkzm_hc-gWerfnFELoHiMLqU
references:
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2011/ms11-045
- https://cve.imfht.com/detail/CVE-2011-1273
- https://www.nsfocus.net/vulndb/16969
- https://cve.imfht.com/detail/CVE-2011-1273?lang=en
- https://www.gdust.edu.cn/jszx/wlaq1/xxtb/index.aspx?id=170
- https://www.h3c.com/cn/d_201807/1092981_30003_0.htm
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2006/ms06-037
- https://www.gsdzj.gov.cn/info/1033/12224.htm
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2011/ms11-045
---

# Microsoft Excel错误记录解析远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iT6xk6llbnR7e7E7kx_pIRInxqdwtczGvLRvd1INqGxZNO3a9eoOiBKQhPoZ1SQk1UuEHBI49YlDFujQlyQy4IRKbkzm_hc-gWerfnFELoHiMLqU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：缓冲区溢出
- **影响产品**：Microsoft Excel
- **收录日期**：2011-06-17
- **PoC 状态**：Not yet public

## 描述

Microsoft Excel是美国微软（Microsoft）公司Office套件中的一款电子表格处理软件。Microsoft Excel在解析Excel电子表格时没有正确验证记录信息。远程攻击者可利用此漏洞完全控制受影响的系统，并随后安装程序；查看、更改或删除数据；或者创建拥有完全用户权限的新帐户。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2011/ms11-045
- https://cve.imfht.com/detail/CVE-2011-1273
- https://www.nsfocus.net/vulndb/16969
- https://cve.imfht.com/detail/CVE-2011-1273?lang=en
- https://www.gdust.edu.cn/jszx/wlaq1/xxtb/index.aspx?id=170
- https://www.h3c.com/cn/d_201807/1092981_30003_0.htm
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2006/ms06-037
- https://www.gsdzj.gov.cn/info/1033/12224.htm
- https://learn.microsoft.com/en-us/security-updates/securitybulletins/2011/ms11-045
