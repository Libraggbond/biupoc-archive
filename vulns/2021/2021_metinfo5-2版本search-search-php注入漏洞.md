---
title: metinfo5.2版本search/search.php注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: metinfo
product: MetInfo
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xThPoqH1PcUc9tJ_OGyDv8tqYF862UFhu82m28v7o7s3JJSwCRhxGQfLPohXheSwwdd-NVDWLG4Ql8zGUWrwEUwk
references:
- https://www.ddpoc.com/DVB-2021-2194.html
---

# metinfo5.2版本search/search.php注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xThPoqH1PcUc9tJ_OGyDv8tqYF862UFhu82m28v7o7s3JJSwCRhxGQfLPohXheSwwdd-NVDWLG4Ql8zGUWrwEUwk) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：MetInfo
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

MetInfo是一款适合企业建站的开源免费CMS建站系统,10年老品牌,支持6种小程序,响应式布局,可视化编辑,SEO友好,支持多语言,网站模板丰富。其中metinfo5.2版本中存在注入漏洞，漏洞文件为search.php，攻击者可以利用该漏洞执行任意SQL语句，如查询数据、下载数据、写入webshell、执行系统命令等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2194.html
