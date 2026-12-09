---
title: 云连ERP管理系统 /gateway/download!download.action 代码执行漏洞
cve: ''
severity: 严重
type: 代码执行
vendor: ''
product: 云连ERP管理系统
published: '2026-07-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DkctmLaOrBVAaUVgcJapXbcMaAV90SMWknjirbZZWAM9cyK20kWpj8-Vn9Xp5tR48NEj0S5WUt-kPGAbLtn3pVCBVOXUpLXPVtr5GKt6UB1MSkX_NH96SC9jRqy86_g
references:
- https://cn-sec.com/archives/3539554.html
- https://cn-sec.com/archives/3518926.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%BA%91%E8%BF%9EPOS-ERP%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%BA%91%E8%BF%9EPOS-ERP%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FdownloadFile%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/xc_214/article/details/144772498
- https://cn-sec.com/archives/3627337.html
---

# 云连ERP管理系统 /gateway/download!download.action 代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DkctmLaOrBVAaUVgcJapXbcMaAV90SMWknjirbZZWAM9cyK20kWpj8-Vn9Xp5tR48NEj0S5WUt-kPGAbLtn3pVCBVOXUpLXPVtr5GKt6UB1MSkX_NH96SC9jRqy86_g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行
- **影响产品**：云连ERP管理系统
- **收录日期**：2026-07-20
- **PoC 状态**：Not yet public

## 描述

云连ERP管理系统是一款面向中小企业的企业资源管理平台，提供财务管理、供应链管理、生产管理等核心功能，广泛应用于制造业和服务业。云连ERP管理系统 /gateway/download!download.action 接口存在代码执行漏洞，攻击者可通过构造恶意OGNL表达式注入到expression参数中，远程执行任意系统命令，获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/3539554.html
- https://cn-sec.com/archives/3518926.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%BA%91%E8%BF%9EPOS-ERP%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%BA%91%E8%BF%9EPOS-ERP%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FdownloadFile%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/xc_214/article/details/144772498
- https://cn-sec.com/archives/3627337.html
