---
title: 万能门店小程序管理系统 /api/wxapps/_Postrequest 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: 万能门店小程序管理系统
published: '2024-12-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_VEN6IJz_jZPfiPRckPiC0mr75UPgfC1YzjUJqpc3tS1FJTwjFU_Gt3qupdkLXA_A3J_NCTBssyj1p2imYn4Fr1fwHRmMmtSie2L6vyP8LwdJk54lu07u2aYF58nrfcee9qgHHBXqVw
references:
- https://mrxn.net/jswz/api-wxapps-_Postrequest-fileread.html
- https://github.com/hackoadmin/POC2/blob/main/%E4%B8%87%E8%83%BD%E9%97%A8%E5%BA%97%E5%B0%8F%E7%A8%8B%E5%BA%8F/%E5%BE%AE%E4%BF%A1%E4%B8%87%E8%83%BD%E9%97%A8%E5%BA%97%E5%B0%8F%E7%A8%8B%E5%BA%8F%E7%B3%BB%E7%BB%9F_requestPost%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3649842.html
- https://www.gm7.org/archives/2774
- https://github.com/Mr-xn/Penetration_Testing_POC
---

# 万能门店小程序管理系统 /api/wxapps/_Postrequest 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_VEN6IJz_jZPfiPRckPiC0mr75UPgfC1YzjUJqpc3tS1FJTwjFU_Gt3qupdkLXA_A3J_NCTBssyj1p2imYn4Fr1fwHRmMmtSie2L6vyP8LwdJk54lu07u2aYF58nrfcee9qgHHBXqVw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：万能门店小程序管理系统
- **收录日期**：2024-12-06
- **PoC 状态**：Not yet public

## 描述

万能门店小程序管理系统是一款功能强大的工具，旨在为各行业商家提供线上线下融合的全方位解决方案。该系统集成了会员管理和会员营销两大核心功能，支持多行业使用，通过后台一键切换版本，满足不同行业商家的个性化需求。系统采用轻量后台，搭载高效服务器，确保小程序运行流畅，提升用户体验。万能门店小程序管理系统的/api/wxapps/_Postrequest接口存在任意文件读取漏洞，未经身份验证的攻击者可以通过该漏洞下载服务器任意文件，包括源代码文件、系统敏感文件、配置文件等等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/api-wxapps-_Postrequest-fileread.html
- https://github.com/hackoadmin/POC2/blob/main/%E4%B8%87%E8%83%BD%E9%97%A8%E5%BA%97%E5%B0%8F%E7%A8%8B%E5%BA%8F/%E5%BE%AE%E4%BF%A1%E4%B8%87%E8%83%BD%E9%97%A8%E5%BA%97%E5%B0%8F%E7%A8%8B%E5%BA%8F%E7%B3%BB%E7%BB%9F_requestPost%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3649842.html
- https://www.gm7.org/archives/2774
- https://github.com/Mr-xn/Penetration_Testing_POC
