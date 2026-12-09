---
title: 泛微OA ReceiveRequestInfoByXml XML实体注入漏洞
cve: ''
severity: 高危
type: XXE
vendor: 泛微
product: 泛微OA
published: '2025-01-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FusPXcyOFCvSDzq4WJ8TwWJirwhiGABPhX-9WM1dElyCNE9gsUgHFWnKbXz0OWN3414bZJrcd63zfQs9QYbZs4KqXgI0bBQcovCIBZjwoodJ
references:
- https://mrxn.net/jswz/e-cology-ReceiveTodoRequestByXml-xmlToMap-XXE.html
- https://github.com/dontian122/POC/blob/main/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEE-Cology%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3deleteRequestInfoByXml%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1877617594108526594
- https://www.cnblogs.com/pursue-security/p/17677321.html
- https://blog.csdn.net/weixin_48539059/article/details/140909942
- https://cn-sec.com/archives/1899864.html
- https://ddpoc.com/DVB-2024-7797.html
---

# 泛微OA ReceiveRequestInfoByXml XML实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FusPXcyOFCvSDzq4WJ8TwWJirwhiGABPhX-9WM1dElyCNE9gsUgHFWnKbXz0OWN3414bZJrcd63zfQs9QYbZs4KqXgI0bBQcovCIBZjwoodJ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XXE
- **影响产品**：泛微OA
- **收录日期**：2025-01-15
- **PoC 状态**：Not yet public

## 描述

XXE漏洞，即XML外部实体注入漏洞，是由于应用程序处理XML输入时，未正确配置或过滤外部实体引用导致的安全漏洞。攻击者可以通过构造恶意XML数据，导致服务器端信息泄露、拒绝服务攻击、远程代码执行等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/e-cology-ReceiveTodoRequestByXml-xmlToMap-XXE.html
- https://github.com/dontian122/POC/blob/main/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEE-Cology%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3deleteRequestInfoByXml%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1877617594108526594
- https://www.cnblogs.com/pursue-security/p/17677321.html
- https://blog.csdn.net/weixin_48539059/article/details/140909942
- https://cn-sec.com/archives/1899864.html
- https://ddpoc.com/DVB-2024-7797.html
