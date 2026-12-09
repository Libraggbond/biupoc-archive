---
title: Microsoft IE Scroll事件远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: microsoft
product: Microsoft IE
published: '2011-10-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yV1Y3nAbj3PsKKCJyLg7-2CtR1n021KrrP-mOQ7qWEdIgxMCJgUJCehWKwEdOZvbbdF7szKWJhCMz4VwOQH0Cnzw9W3n3jj7Mw
references:
- https://cve.imfht.com/detail/CVE-2011-1993
- https://www.ruijie.com.cn/cp/xw-cp-aq-ipswxbk/29537
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2011/ms11-081
- https://www.51cto.com/article/180237.html
---

# Microsoft IE Scroll事件远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yV1Y3nAbj3PsKKCJyLg7-2CtR1n021KrrP-mOQ7qWEdIgxMCJgUJCehWKwEdOZvbbdF7szKWJhCMz4VwOQH0Cnzw9W3n3jj7Mw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Microsoft IE
- **收录日期**：2011-10-12
- **PoC 状态**：Not yet public

## 描述

Microsoft Internet Explorer是美国微软（Microsoft）公司发布的Windows操作系统中默认捆绑的Web浏览器。 Microsoft Internet Explorer 6至9版本在Scroll事件的处理上存在内存破坏漏洞。当IE访问已经删除的对象的方式时，远程攻击者可利用此漏洞来执行远程代码或导致内存破坏。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cve.imfht.com/detail/CVE-2011-1993
- https://www.ruijie.com.cn/cp/xw-cp-aq-ipswxbk/29537
- https://learn.microsoft.com/zh-cn/security-updates/securitybulletins/2011/ms11-081
- https://www.51cto.com/article/180237.html
