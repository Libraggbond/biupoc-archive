---
title: 泛微-EMobile cdnfile 任意文件读取致远程代码执行漏洞
cve: ''
severity: 严重
type: 文件读取
vendor: 泛微
product: 泛微EMobile
published: '2024-09-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2eHpEv4GDZgUtaX1DZ2Qr9jQXaLNj4VmOu1h5PGKyDEvzgqOBtCUVeqUjP4Ncs2VdLbp5On4W3rbcIvoeGL-341bWe39b7-rgfPaR1zH1IvrSuA2YCdJMMt9CfhDNh0
references: []
---

# 泛微-EMobile cdnfile 任意文件读取致远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2eHpEv4GDZgUtaX1DZ2Qr9jQXaLNj4VmOu1h5PGKyDEvzgqOBtCUVeqUjP4Ncs2VdLbp5On4W3rbcIvoeGL-341bWe39b7-rgfPaR1zH1IvrSuA2YCdJMMt9CfhDNh0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件读取
- **影响产品**：泛微EMobile
- **收录日期**：2024-09-18
- **PoC 状态**：Not yet public

## 描述

泛微e-mobile存在接口/client/cdnfile，该接口存在未授权路由导致文件读取，通过读取数据库文件可以提取出ecology集成用户信息，获取到一个普通权限的token，进一步利用权限提升获取sysadmin token，最终任意文件写入覆盖模板文件getshell。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
