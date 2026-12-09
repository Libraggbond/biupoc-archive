---
title: 泛微e-cology 9 /weaver/weaver.email.FileDownloadLocation/login/LoginSSOxjsp/x.FileDownloadLocation SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 泛微
product: 泛微e-cology
published: '2024-12-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/616hzmnaOjOCeRLCs4eI10U-AwdTP7BxMHJFh16YuJo6h8x5ECrXpdPjNJrvrGlSuyeX8I1xKNEaHsbJRXGIRU3NWPXipweapwvYVOl35o2eaVux-d_rmqBISP6DZFaGwkxCF9mBBI-xJgiiRS4SUcDGpA
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEe-cology9%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3FileDownloadLocation%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3765723.html
- https://qkl.seebug.org/vuldb/ssvid-90498
- https://www.wlaqsys.com/archives/12979
---

# 泛微e-cology 9 /weaver/weaver.email.FileDownloadLocation/login/LoginSSOxjsp/x.FileDownloadLocation SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/616hzmnaOjOCeRLCs4eI10U-AwdTP7BxMHJFh16YuJo6h8x5ECrXpdPjNJrvrGlSuyeX8I1xKNEaHsbJRXGIRU3NWPXipweapwvYVOl35o2eaVux-d_rmqBISP6DZFaGwkxCF9mBBI-xJgiiRS4SUcDGpA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：泛微e-cology
- **收录日期**：2024-12-20
- **PoC 状态**：Not yet public

## 描述

泛微协同管理应用平台e-cology是一款企业级协同管理平台，涵盖企业信息门户、知识文档管理、工作流程管理、人力资源管理、客户关系管理、项目管理、财务管理、资产管理、供应链管理及数据中心功能。泛微协同管理应用平台e-cology的x.FileDownloadLocation接口存在SQL注入漏洞，未经身份验证的远程攻击者可以通过该漏洞获取数据库中的敏感信息（如管理员后台密码、用户个人信息），甚至在高权限情况下向服务器写入恶意代码，进一步获取系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B3%9B%E5%BE%AEOA/%E6%B3%9B%E5%BE%AEe-cology9%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3FileDownloadLocation%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3765723.html
- https://qkl.seebug.org/vuldb/ssvid-90498
- https://www.wlaqsys.com/archives/12979
