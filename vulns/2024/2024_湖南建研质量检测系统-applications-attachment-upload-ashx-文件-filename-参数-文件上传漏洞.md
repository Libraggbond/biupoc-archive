---
title: 湖南建研质量检测系统 /Applications/Attachment/upload.ashx 文件 filename 参数 文件上传漏洞
cve: ''
severity: 高危
type: 任意文件上传
vendor: ''
product: 湖南建研质量检测系统
published: '2024-05-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6xucByDXq0BGYld7kj4trPpe5ddsFsLuIQIlC0cxkjnhLI74Gg0uRHOth2fzfxZBAV15E2O71xBGpSUUSdc1PkUsWBj_mFAQYJxhU4D29-HDZgVPb_hjFKG6dfZSm3d7yZjsMBELhCZGkP8vEGZeS9lgvXD45wIB__JBEHhk9HKdBHzcdQ
references:
- https://www.ddpoc.com/DVB-2024-7093.html
---

# 湖南建研质量检测系统 /Applications/Attachment/upload.ashx 文件 filename 参数 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6xucByDXq0BGYld7kj4trPpe5ddsFsLuIQIlC0cxkjnhLI74Gg0uRHOth2fzfxZBAV15E2O71xBGpSUUSdc1PkUsWBj_mFAQYJxhU4D29-HDZgVPb_hjFKG6dfZSm3d7yZjsMBELhCZGkP8vEGZeS9lgvXD45wIB__JBEHhk9HKdBHzcdQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件上传
- **影响产品**：湖南建研质量检测系统
- **收录日期**：2024-05-13
- **PoC 状态**：Not yet public

## 描述

湖南建研检测系统是一种用于监控和管理产品质量的系统,它通过对产品进行检测和分析,帮助企业提高产品质量,减少质量问题和风险,并提供数据支持用于决策和改进湖南建研检测系统的/Applications/Attachment/upload.ashx文件存在文件上传功能,攻击者通过上传txt文件后再利用/Standard/Editor/API/File.cshtml的act参数实现文件类型的修改后,实现恶意代码执行或获取服务器控制权限

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-7093.html
