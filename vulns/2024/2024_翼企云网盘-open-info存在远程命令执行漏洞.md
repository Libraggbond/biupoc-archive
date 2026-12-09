---
title: 翼企云网盘 open-info存在远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: 翼企云网盘
published: '2024-08-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3pz8fTz-l7U_6hTS7thZ9ur7P_9psNlaLQyf0FPagqMwZ9o6-wyUFZnOv_IA512PVz1NWYaQ_Qb2wdTKMkr8ZnDxQDTDZgJJ45JePceFeMki9A
references: []
---

# 翼企云网盘 open-info存在远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3pz8fTz-l7U_6hTS7thZ9ur7P_9psNlaLQyf0FPagqMwZ9o6-wyUFZnOv_IA512PVz1NWYaQ_Qb2wdTKMkr8ZnDxQDTDZgJJ45JePceFeMki9A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：翼企云网盘
- **收录日期**：2024-08-06
- **PoC 状态**：Not yet public

## 描述

翼企云针对企业文件管理在数据不断增长的情况下，造成企业、政府文档管理低效而开发的文档管理系统，在不改变用户使用习惯的前提下，为企业、政府提供高效文档管理利器，力助企业以高性价比的解决方式实现文件的无限存储、共享及协作，便捷移动办公，大幅提高工作效率！由于该应用对前端传入的字符串进行了不安全的反序列化，攻击者可通过构造恶意请求，反序列化任意类并传入恶意参数，造成php反序列化，在目标服务器上执行恶意类，从而控制服务器。翼企云网盘远程命令执行漏洞利用难度极低，可在未登录的状态下直接发送恶意请求包造成利用，可能被蠕虫、黑客组织批量利用，造成海量敏感信息泄漏、服务器失陷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
