---
title: 汉王e脸通综合管理平台 /manage/authMultiplePeople/getGroupEmployee.do SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 汉王
product: 汉王e脸通综合管理平台
published: '2025-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/abQDbbSya5G-h-Eryr6Tl49GW_QgAoFYebFLnO5DNJeF0glSWMvt64xwvCSxUbGOSSjNWPFMgYmVqOJmCPQooRMHWG1bcup4hISXdewtHwn4JPDhXjVLlNbYCFG5KYZ5fuamCzGLHY_VoERfx77SIjJVMDgtzIeazi4
references:
- https://github.com/kk12-30/2025hvv
- https://mrxn.net/jswz/hanvon-efacego-getGroupEmployee-sqli.html
- https://cn-sec.com/archives/4229944.html
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
---

# 汉王e脸通综合管理平台 /manage/authMultiplePeople/getGroupEmployee.do SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/abQDbbSya5G-h-Eryr6Tl49GW_QgAoFYebFLnO5DNJeF0glSWMvt64xwvCSxUbGOSSjNWPFMgYmVqOJmCPQooRMHWG1bcup4hISXdewtHwn4JPDhXjVLlNbYCFG5KYZ5fuamCzGLHY_VoERfx77SIjJVMDgtzIeazi4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：汉王e脸通综合管理平台
- **收录日期**：2025-11-21
- **PoC 状态**：Not yet public

## 描述

汉王e脸通综合管理平台是汉王公司研发的一款基于生物识别技术的智慧园区管理软件，集成了考勤管理、门禁管理、访客管理、巡更管理、消费管理、车控管理、梯控管理、人事管理等多个模块。攻击者除了可以利用 SQL 注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/kk12-30/2025hvv
- https://mrxn.net/jswz/hanvon-efacego-getGroupEmployee-sqli.html
- https://cn-sec.com/archives/4229944.html
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
