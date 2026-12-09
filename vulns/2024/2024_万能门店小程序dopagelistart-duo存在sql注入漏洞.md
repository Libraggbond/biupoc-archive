---
title: 万能门店小程序doPagelistArt_duo存在sql注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 万能门店小程序
published: '2024-12-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RYB35daZ3PGv7o-p5TqDGP5xHJlZwUnhWGlRV5q0lw-6swO3DgwqKMC6Ry4tBxzICON0DpUs7i_2e6wyhEN_fb2EdmjKvy1mN4pnowcCmt5GKXMn150
references:
- https://ddpoc.com/DVB-2024-8551.html
- https://mrxn.net/jswz/api-wxapps-dopageduoproductsinfo-sqli.html
- https://cn-sec.com/archives/3425031.html
- https://www.ddpoc.com/DVB-2025-8757.html
- https://github.com/ywe525/POC-2025/blob/main/%E4%B8%87%E8%83%BD%E9%97%A8%E5%BA%97%E5%B0%8F%E7%A8%8B%E5%BA%8F/%E4%B8%87%E8%83%BD%E9%97%A8%E5%BA%97%E5%B0%8F%E7%A8%8B%E5%BA%8FdoPageGetFormList%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/api-wxapps-doPageGuiz-sqli.html
- https://www.tutusec.com/1613.html
---

# 万能门店小程序doPagelistArt_duo存在sql注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RYB35daZ3PGv7o-p5TqDGP5xHJlZwUnhWGlRV5q0lw-6swO3DgwqKMC6Ry4tBxzICON0DpUs7i_2e6wyhEN_fb2EdmjKvy1mN4pnowcCmt5GKXMn150) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：万能门店小程序
- **收录日期**：2024-12-04
- **PoC 状态**：Not yet public

## 描述

万能门店小程序DIY建站无限独立版非微擎应用，独立版是基于国内很火的ThinkPHP5框架开发的，适用于各行各业小程序、企业门店小程序，万能门店小程序doPagelistArt_duo存在sql注入漏洞，攻击者可以利用该漏洞获取服务器敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2024-8551.html
- https://mrxn.net/jswz/api-wxapps-dopageduoproductsinfo-sqli.html
- https://cn-sec.com/archives/3425031.html
- https://www.ddpoc.com/DVB-2025-8757.html
- https://github.com/ywe525/POC-2025/blob/main/%E4%B8%87%E8%83%BD%E9%97%A8%E5%BA%97%E5%B0%8F%E7%A8%8B%E5%BA%8F/%E4%B8%87%E8%83%BD%E9%97%A8%E5%BA%97%E5%B0%8F%E7%A8%8B%E5%BA%8FdoPageGetFormList%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/api-wxapps-doPageGuiz-sqli.html
- https://www.tutusec.com/1613.html
