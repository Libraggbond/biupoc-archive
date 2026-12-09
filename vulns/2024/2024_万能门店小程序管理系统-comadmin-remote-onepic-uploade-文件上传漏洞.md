---
title: 万能门店小程序管理系统 /comadmin/Remote/onepic_uploade 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 万能门店小程序管理系统
published: '2024-11-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/f9ZBL1_RGiFyXvwpaa21S1NpVuSXJrv_YkXzGyUzyTMvPVF3F0_m77ptFwpfSRZ4a8tMUgjYaiNRZCtXBm-eF7jUZRmgHpjJ1kOgqCJPK8xZOhl_gQHH-jNW0SnnrlzBY2oXjKQ-5qyfHZcZXTE8
references:
- https://mrxn.net/jswz/api-wxapps-onepic_uploade-fileupload.html
- https://github.com/adysec/POC/blob/main/wpoc/%E4%B8%87%E8%83%BD%E9%97%A8%E5%BA%97%E5%B0%8F%E7%A8%8B%E5%BA%8F/%E4%B8%87%E8%83%BD%E9%97%A8%E5%BA%97%E5%B0%8F%E7%A8%8B%E5%BA%8F%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Fonepic_uploade%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3521423.html
- https://cn-sec.com/archives/3444935.html
- https://web.icgshop.com/xcx/31018.html
- https://github.com/Mr-xn/Penetration_Testing_POC
---

# 万能门店小程序管理系统 /comadmin/Remote/onepic_uploade 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/f9ZBL1_RGiFyXvwpaa21S1NpVuSXJrv_YkXzGyUzyTMvPVF3F0_m77ptFwpfSRZ4a8tMUgjYaiNRZCtXBm-eF7jUZRmgHpjJ1kOgqCJPK8xZOhl_gQHH-jNW0SnnrlzBY2oXjKQ-5qyfHZcZXTE8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：万能门店小程序管理系统
- **收录日期**：2024-11-29
- **PoC 状态**：Not yet public

## 描述

万能门店小程序管理系统是一款功能强大的工具，旨在为各行业商家提供线上线下融合的全方位解决方案。该系统集成了会员管理和会员营销两大核心功能，支持多行业使用，通过后台一键切换版本，满足不同行业商家的个性化需求。系统采用轻量后台，搭载高效服务器，确保小程序运行流畅，提升用户体验。万能门店小程序管理系统的onepic_uploade接口存在任意文件上传漏洞，未经身份验证的攻击者可以通过该漏洞上传恶意文件，执行任意代码，写入后门，获取服务器权限，进而控制整个web服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/api-wxapps-onepic_uploade-fileupload.html
- https://github.com/adysec/POC/blob/main/wpoc/%E4%B8%87%E8%83%BD%E9%97%A8%E5%BA%97%E5%B0%8F%E7%A8%8B%E5%BA%8F/%E4%B8%87%E8%83%BD%E9%97%A8%E5%BA%97%E5%B0%8F%E7%A8%8B%E5%BA%8F%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9Fonepic_uploade%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3521423.html
- https://cn-sec.com/archives/3444935.html
- https://web.icgshop.com/xcx/31018.html
- https://github.com/Mr-xn/Penetration_Testing_POC
