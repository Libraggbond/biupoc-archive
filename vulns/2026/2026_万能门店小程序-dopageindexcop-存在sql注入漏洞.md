---
title: 万能门店小程序 doPageindexCop 存在sql注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 万能门店小程序
published: '2026-01-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/t7AimPrjj0UdCLg_7TiV60yvuquEymeQ9AMi8HlnBocP92bR2cWe7hJakY6xKOMkqHl1aj49TwZIksoT7pBfgx4MLRLy4Fr_T8X9nOWF0Q2xshMY8A
references:
- https://mrxn.net/jswz/api-wxapps-doPageindexCop-sqli.html
- https://www.ddpoc.com/DVB-2026-10740.html
- https://mrxn.net/jswz/api-wxapps-dopagefxcount-sqli.html
- https://cn-sec.com/archives/3870314.html
- https://github.com/ywe525/POC-2025/blob/main/%E4%B8%87%E8%83%BD%E9%97%A8%E5%BA%97%E5%B0%8F%E7%A8%8B%E5%BA%8F/%E4%B8%87%E8%83%BD%E9%97%A8%E5%BA%97%E5%B0%8F%E7%A8%8B%E5%BA%8FdoPageGetFormList%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/api-wxapps-doPagemycoupon-sqli.html
- https://cn-sec.com/archives/3425031.html
---

# 万能门店小程序 doPageindexCop 存在sql注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/t7AimPrjj0UdCLg_7TiV60yvuquEymeQ9AMi8HlnBocP92bR2cWe7hJakY6xKOMkqHl1aj49TwZIksoT7pBfgx4MLRLy4Fr_T8X9nOWF0Q2xshMY8A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：万能门店小程序
- **收录日期**：2026-01-28
- **PoC 状态**：Not yet public

## 描述

万能门店小程序 doPageindexCop 存在sql注入漏洞，攻击者可以利用该漏洞获取服务器敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/api-wxapps-doPageindexCop-sqli.html
- https://www.ddpoc.com/DVB-2026-10740.html
- https://mrxn.net/jswz/api-wxapps-dopagefxcount-sqli.html
- https://cn-sec.com/archives/3870314.html
- https://github.com/ywe525/POC-2025/blob/main/%E4%B8%87%E8%83%BD%E9%97%A8%E5%BA%97%E5%B0%8F%E7%A8%8B%E5%BA%8F/%E4%B8%87%E8%83%BD%E9%97%A8%E5%BA%97%E5%B0%8F%E7%A8%8B%E5%BA%8FdoPageGetFormList%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/api-wxapps-doPagemycoupon-sqli.html
- https://cn-sec.com/archives/3425031.html
