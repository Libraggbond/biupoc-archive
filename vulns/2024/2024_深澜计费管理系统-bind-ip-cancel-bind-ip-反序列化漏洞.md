---
title: 深澜计费管理系统 bind-ip/cancel-bind-ip 反序列化漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: ''
product: 深澜计费管理系统
published: '2024-07-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/p86qionqMrIhE-hDZNd4DcRm1ylPdQDWt-KgreQOdIdGZzesL-YseqHUv9ovxZhGGTbGkvlMne6n9Fh4IL7h0wpMdgORd7mu-8gDynS4HKIcuUMk__4KgjE
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E6%B7%B1%E6%BE%9C%E8%AE%A1%E8%B4%B9%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E6%B7%B1%E6%BE%9C%E8%AE%A1%E8%B4%B9%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Fstrategy%E5%AD%98%E5%9C%A8%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96RCE%E6%BC%8F%E6%B4%9E.md
- https://github.com/adminlove520/pocWiki/blob/main/%E6%B7%B1%E6%BE%9C%E8%AE%A1%E8%B4%B9%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Fbind-ip%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E(XVE-2024-18750).md
- https://www.secevery.com/toBugInfo?id=1818226997164417026
- https://github.com/Mr-xn/Penetration_Testing_POC/blob/master/books/%E6%B7%B1%E6%BE%9C%E8%AE%A1%E8%B4%B9%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1%5BSSRF_%E6%96%87%E4%BB%B6%E4%B8%8B%E8%BD%BD_%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96RCE_SQL%E6%B3%A8%E5%85%A5%5D.html
- https://bbs.decoyit.com/thread-775-1-1.html
---

# 深澜计费管理系统 bind-ip/cancel-bind-ip 反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/p86qionqMrIhE-hDZNd4DcRm1ylPdQDWt-KgreQOdIdGZzesL-YseqHUv9ovxZhGGTbGkvlMne6n9Fh4IL7h0wpMdgORd7mu-8gDynS4HKIcuUMk__4KgjE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：深澜计费管理系统
- **收录日期**：2024-07-19
- **PoC 状态**：Not yet public

## 描述

反序列化漏洞主要发生在应用程序未对用户输入的序列化字符串进行充分检查的情况下，攻击者可以通过构造恶意的序列化数据来进行攻击，从而控制应用程序的行为，执行任意代码，访问或修改敏感数据，甚至可能导致整个系统的控制权被攻陷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E6%B7%B1%E6%BE%9C%E8%AE%A1%E8%B4%B9%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E6%B7%B1%E6%BE%9C%E8%AE%A1%E8%B4%B9%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Fstrategy%E5%AD%98%E5%9C%A8%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96RCE%E6%BC%8F%E6%B4%9E.md
- https://github.com/adminlove520/pocWiki/blob/main/%E6%B7%B1%E6%BE%9C%E8%AE%A1%E8%B4%B9%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Fbind-ip%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E(XVE-2024-18750).md
- https://www.secevery.com/toBugInfo?id=1818226997164417026
- https://github.com/Mr-xn/Penetration_Testing_POC/blob/master/books/%E6%B7%B1%E6%BE%9C%E8%AE%A1%E8%B4%B9%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E4%BB%A3%E7%A0%81%E5%AE%A1%E8%AE%A1%5BSSRF_%E6%96%87%E4%BB%B6%E4%B8%8B%E8%BD%BD_%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96RCE_SQL%E6%B3%A8%E5%85%A5%5D.html
- https://bbs.decoyit.com/thread-775-1-1.html
