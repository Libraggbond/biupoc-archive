---
title: 英飞达医学影像存档与通信系统 /webservices/Upload.asmx 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传,HW-2024
vendor: ''
product: 英飞达医学影像存档与通信系统
published: '2024-10-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6i8CLjasolbsMc1TvXl1PIAamysQ4DlNC6C0Qtztixdof3agV1cG-3dnvy2VX1lc3YQCjsOkKe39Tuc7q7Z0tTfCpPdsR1ZDtoivcnqNnllGyd2i1qUALi5kZhjuMTZ2khQXt4uF4gGV_dmS_MjNM0c
references: []
---

# 英飞达医学影像存档与通信系统 /webservices/Upload.asmx 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6i8CLjasolbsMc1TvXl1PIAamysQ4DlNC6C0Qtztixdof3agV1cG-3dnvy2VX1lc3YQCjsOkKe39Tuc7q7Z0tTfCpPdsR1ZDtoivcnqNnllGyd2i1qUALi5kZhjuMTZ2khQXt4uF4gGV_dmS_MjNM0c) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传,HW-2024
- **影响产品**：英飞达医学影像存档与通信系统
- **收录日期**：2024-10-25
- **PoC 状态**：Not yet public

## 描述

英飞达医学影像存档与通信系统，它是应用在医院影像科室的系统，主要的任务就是把日常产生的各种医学影像通过各种接口以数字化的方式海量保存起来，当需要的时候在一定的授权下能够很快的调回使用，同时增加一些辅助诊断管理功能。英飞达医学影像存档与通信系统Upload.asmx 接口任意文件上传漏洞，未经身份攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个 web 服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
