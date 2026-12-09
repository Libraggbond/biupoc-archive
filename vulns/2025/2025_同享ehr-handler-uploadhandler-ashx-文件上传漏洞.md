---
title: 同享EHR Handler/UploadHandler.ashx 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 同享EHR
published: '2025-12-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ICKpW5RUUoPObTWGurABolBCPLmTZjtUPxOzENbRviSi_Izw8AJ1uCOCiYW5ZbTKHC7Y7tRMdwtnyWZuL2gWgoENKJfK4RbX_A_25g
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E5%90%8C%E4%BA%AB%E4%BA%BA%E5%8A%9B%E7%AE%A1%E7%90%86%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0/%E5%90%8C%E4%BA%AB%E4%BA%BA%E5%8A%9B%E7%AE%A1%E7%90%86%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0UploadHandler%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3036170.html
- https://blog.csdn.net/wan___she__pi/article/details/141460663
- https://blog.csdn.net/weixin_45790890/article/details/141351783
- https://cn-sec.com/archives/3081990.html
- https://blog.csdn.net/weixin_45790890/article/details/141137476
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%90%8C%E4%BA%AB%E4%BA%BA%E5%8A%9B%E7%AE%A1%E7%90%86%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0/%E5%90%8C%E4%BA%AB%E4%BA%BA%E5%8A%9B%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FhdlUploadFile.ashx%E5%AD%98%E5%9C%A8%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://k0u1g.cn/VulnLib/%E6%BC%8F%E6%B4%9E%E5%BA%932024.html
---

# 同享EHR Handler/UploadHandler.ashx 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ICKpW5RUUoPObTWGurABolBCPLmTZjtUPxOzENbRviSi_Izw8AJ1uCOCiYW5ZbTKHC7Y7tRMdwtnyWZuL2gWgoENKJfK4RbX_A_25g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：同享EHR
- **收录日期**：2025-12-12
- **PoC 状态**：Not yet public

## 描述

同享EHR是一款人力资源管理平台，提供全面的人力资源管理功能。目标系统的UploadHandler.ashx接口存在文件上传漏洞。攻击者可通过构造恶意参数实现目录跳转，上传ASPX恶意脚本文件，最终可通过指定路径访问恶意文件，实现远程代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E5%90%8C%E4%BA%AB%E4%BA%BA%E5%8A%9B%E7%AE%A1%E7%90%86%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0/%E5%90%8C%E4%BA%AB%E4%BA%BA%E5%8A%9B%E7%AE%A1%E7%90%86%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0UploadHandler%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3036170.html
- https://blog.csdn.net/wan___she__pi/article/details/141460663
- https://blog.csdn.net/weixin_45790890/article/details/141351783
- https://cn-sec.com/archives/3081990.html
- https://blog.csdn.net/weixin_45790890/article/details/141137476
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%90%8C%E4%BA%AB%E4%BA%BA%E5%8A%9B%E7%AE%A1%E7%90%86%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0/%E5%90%8C%E4%BA%AB%E4%BA%BA%E5%8A%9B%E8%B5%84%E6%BA%90%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FhdlUploadFile.ashx%E5%AD%98%E5%9C%A8%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://k0u1g.cn/VulnLib/%E6%BC%8F%E6%B4%9E%E5%BA%932024.html
