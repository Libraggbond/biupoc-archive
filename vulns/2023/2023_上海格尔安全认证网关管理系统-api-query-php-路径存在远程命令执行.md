---
title: 上海格尔安全认证网关管理系统 /api/query.php 路径存在远程命令执行
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: 格尔安全认证网关
published: '2023-03-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nAb0_DPpiKZGcKwKrxcW_3JCJx4AKtuIXE5B49WGlUm5HxTS7Hfb_qZp70MX5jRpiNCEx7M16VCu6XeYCoiZuEGFZ9DHaIin68DkAgCQr5UkGxLwB2TZptscgC1ztPQIu2Chmj7gp2y2FX4zcwWzjYKc3g
references: []
---

# 上海格尔安全认证网关管理系统 /api/query.php 路径存在远程命令执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nAb0_DPpiKZGcKwKrxcW_3JCJx4AKtuIXE5B49WGlUm5HxTS7Hfb_qZp70MX5jRpiNCEx7M16VCu6XeYCoiZuEGFZ9DHaIin68DkAgCQr5UkGxLwB2TZptscgC1ztPQIu2Chmj7gp2y2FX4zcwWzjYKc3g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：格尔安全认证网关
- **收录日期**：2023-03-14
- **PoC 状态**：Not yet public

## 描述

上海格尔安全认证网关管理系统api/query.php文件service_path参数命令执行，可在服务器上执行任意命令，写入后门，从而入侵服务器，获取服务器的管理员权限，危害巨大。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
