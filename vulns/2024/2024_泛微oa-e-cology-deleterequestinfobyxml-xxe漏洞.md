---
title: 泛微OA E-Cology deleteRequestInfoByXml XXE漏洞
cve: ''
severity: 中危
type: XXE
vendor: 泛微
product: 泛微OA
published: '2024-08-05 18:13:13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5PI2xm0xUJeIsrfs7bYUl1Dl_CnEy1tuPSM5XdzNbuDGsGSufmVLbmeViP1PABwrt3DlQ6GAGoY3dSYkLiphBRadmD72N8xf3EhJ
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEE-Cology%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3deleteRequestInfoByXml%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://ddpoc.com/DVB-2024-7797.html
- https://www.cnblogs.com/pursue-security/p/17677321.html
- https://www.cnblogs.com/uein/p/17604841.html
- https://blog.csdn.net/weixin_48539059/article/details/140909942
- https://github.com/Sec-Fork/POC-20240918/blob/main/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEE-Cology%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3deleteRequestInfoByXml%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/e-cology-ReceiveTodoRequestByXml-xmlToMap-XXE.html
---

# 泛微OA E-Cology deleteRequestInfoByXml XXE漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5PI2xm0xUJeIsrfs7bYUl1Dl_CnEy1tuPSM5XdzNbuDGsGSufmVLbmeViP1PABwrt3DlQ6GAGoY3dSYkLiphBRadmD72N8xf3EhJ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XXE
- **影响产品**：泛微OA
- **收录日期**：2024-08-05 18:13:13
- **PoC 状态**：Not yet public

## 描述

XXE漏洞，即XML外部实体注入漏洞，是由于应用程序处理XML输入时，未正确配置或过滤外部实体引用导致的安全漏洞。攻击者可以通过构造恶意XML数据，导致服务器端信息泄露、拒绝服务攻击、远程代码执行等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEE-Cology%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3deleteRequestInfoByXml%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://ddpoc.com/DVB-2024-7797.html
- https://www.cnblogs.com/pursue-security/p/17677321.html
- https://www.cnblogs.com/uein/p/17604841.html
- https://blog.csdn.net/weixin_48539059/article/details/140909942
- https://github.com/Sec-Fork/POC-20240918/blob/main/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEE-Cology%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3deleteRequestInfoByXml%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/e-cology-ReceiveTodoRequestByXml-xmlToMap-XXE.html
