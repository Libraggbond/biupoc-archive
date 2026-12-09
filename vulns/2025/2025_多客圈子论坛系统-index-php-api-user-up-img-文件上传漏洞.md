---
title: 多客圈子论坛系统 /index.php/api/User/up_img 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 多客圈子论坛系统
published: '2025-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Me5PAeobIwtx76Kf0MCF7Z7d0shntBq6_X0pBoUQzpmFa5Gb3_YvaAlN2FRhCqIhCv_tNRi4USKDo-cHR56yrE0W5QyMVmX85Kyy344Q6ZSDcgBc9ZSx0FJqtA10yMHrxA
references:
- https://blog.csdn.net/2401_89031096/article/details/160306231
- https://github.com/zan8in/wy876-POC
---

# 多客圈子论坛系统 /index.php/api/User/up_img 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Me5PAeobIwtx76Kf0MCF7Z7d0shntBq6_X0pBoUQzpmFa5Gb3_YvaAlN2FRhCqIhCv_tNRi4USKDo-cHR56yrE0W5QyMVmX85Kyy344Q6ZSDcgBc9ZSx0FJqtA10yMHrxA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：多客圈子论坛系统
- **收录日期**：2025-11-21
- **PoC 状态**：Not yet public

## 描述

多客圈子论坛系统是一款全开源支持免费商用的圈子社区论坛系统。多客圈子论坛系统的 /index.php/api/User/up_img 接口存在文件上传漏洞，攻击者可通过该漏洞上传恶意文件，未经身份验证的远程攻击者可利用该漏洞执行任意代码，写入 WebShell，从而进一步控制服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/2401_89031096/article/details/160306231
- https://github.com/zan8in/wy876-POC
