---
title: Apple Safari Webkit匿名Frame远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: apple
product: Safari
published: '2022-02-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/I18yE4sOOSW_F-xKBAx5_LSbLBIT7Pd0PRy8GQFL0YDfwfN9y0fcp3jKXxaLWH-_gLl1prYrIzqNWUFf0fvFiVjiwqoBjJeo628n62p1Gk95
references:
- https://www.zerodayinitiative.com/advisories/published/2011/
- https://www.ptt.cc/bbs/Bugtraq/M.1303322464.A.419.html
- https://github.com/vah13/test/blob/master/zdi
---

# Apple Safari Webkit匿名Frame远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/I18yE4sOOSW_F-xKBAx5_LSbLBIT7Pd0PRy8GQFL0YDfwfN9y0fcp3jKXxaLWH-_gLl1prYrIzqNWUFf0fvFiVjiwqoBjJeo628n62p1Gk95) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Safari
- **收录日期**：2022-02-08
- **PoC 状态**：Not yet public

## 描述

Apple Apple Safari是美国苹果（Apple）公司开发的一款Web浏览器，是Mac OS X和iOS操作系统附带的默认浏览器。 用户访问恶意页面或打开恶意文件时，导致Apple Safari Webkit中存在任意代码执行漏洞。该漏洞源于frame元素的库的实现，当解析嵌入到SVG文档中的畸形文档时，该库会在frame元素周围创建匿名block。可以借助只读.textContent属性释放该匿名block，导致引用一个child元素。远程攻击者可以通过访问该child元素导致执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.zerodayinitiative.com/advisories/published/2011/
- https://www.ptt.cc/bbs/Bugtraq/M.1303322464.A.419.html
- https://github.com/vah13/test/blob/master/zdi
