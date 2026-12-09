---
title: 金航网上阅卷系统 yjLogin SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: Gin
published: '2021-08-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/MLqbmuWxQHFH5ST0dcUwD46hVFB7tEIzzC0-uKubDeMtKL_8KKj7cWu5Sy-JTVF5q0zXujDm-3daIXQJHxZ2qGOttYqPeBWK8wd4
references:
- https://www.ddpoc.com/DVB-2021-2695.html
---

# 金航网上阅卷系统 yjLogin SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MLqbmuWxQHFH5ST0dcUwD46hVFB7tEIzzC0-uKubDeMtKL_8KKj7cWu5Sy-JTVF5q0zXujDm-3daIXQJHxZ2qGOttYqPeBWK8wd4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Gin
- **收录日期**：2021-08-11
- **PoC 状态**：Not yet public

## 描述

金航计算机科技有限公司主要是以研发教学软件为主，近年来，网上阅卷系统在高考、中考等各类大型考试中逐渐普及，网上阅卷系统具有安全、快捷、准确的特性。衡水金航计算机科技有限公司金航网上阅卷系统 /yjLogin code参数 存在SQL注入漏洞,攻击者可利用获取系统敏感信息,控制服务器权限等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2695.html
