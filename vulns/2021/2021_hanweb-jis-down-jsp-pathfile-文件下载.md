---
title: Hanweb jis down.jsp pathfile-文件下载
cve: ''
severity: 低危
type: 任意文件下载
vendor: ''
product: Hanweb
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_u2iaqCUSgiHKMX6McA70LXyJQyzs9_sfUAvYJm3Xnk5-FlDsoYt10VocUOEI35rwUzccNciYf2dy8ruSXaAdsX-
references:
- https://www.ddpoc.com/DVB-2021-1075.html
---

# Hanweb jis down.jsp pathfile-文件下载

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_u2iaqCUSgiHKMX6McA70LXyJQyzs9_sfUAvYJm3Xnk5-FlDsoYt10VocUOEI35rwUzccNciYf2dy8ruSXaAdsX-) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：任意文件下载
- **影响产品**：Hanweb
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Hanweb 【涉及版本】downfile.jsp 【漏洞描述】目标存在如下问题，可以下载网站上的文件。down.jsp中pathfile参数未过滤，导致文件被下载。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1075.html
