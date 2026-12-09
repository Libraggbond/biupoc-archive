---
title: 锐捷EG 易网关 /login.php 路径存在远程命令执行
cve: ''
severity: 严重
type: 远程代码执行
vendor: 锐捷
product: 锐捷EG
published: '2023-03-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nklwGLWXq3VhjhQQF4O0Qh9XJAHTCkq5djMIISozBvgxVN7tPI0IWOsFlm1ZTiqgG3xp5z4N717vV1_PuG0_dQhfg5BoQXAIDQ3VEszVEV4EIQVf6CbF
references:
- https://stack.chaitin.com/vuldb/detail/2740431a-3fae-439d-a615-d85824a0cece
---

# 锐捷EG 易网关 /login.php 路径存在远程命令执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nklwGLWXq3VhjhQQF4O0Qh9XJAHTCkq5djMIISozBvgxVN7tPI0IWOsFlm1ZTiqgG3xp5z4N717vV1_PuG0_dQhfg5BoQXAIDQ3VEszVEV4EIQVf6CbF) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：锐捷EG
- **收录日期**：2023-03-13
- **PoC 状态**：Not yet public

## 描述

EasyGate易网关是锐捷网络公司推出的一款解决当下网络出口难题的多业务综合网关产品。锐捷EG易网关某文件存在命令执行漏洞，可获取管理员明文密码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/2740431a-3fae-439d-a615-d85824a0cece
