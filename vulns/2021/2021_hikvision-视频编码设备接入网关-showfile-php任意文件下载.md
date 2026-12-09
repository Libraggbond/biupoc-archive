---
title: HIKVISION 视频编码设备接入网关 showFile.php任意文件下载
cve: ''
severity: 高危
type: 任意文件下载
vendor: hikvision
product: HIKVISION
published: '2021-09-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9TRH6v-M__OYzupryJdRYpBGnqXI0kZdZ5QR2EVhfmsrN3_9Dp_qmotyFvegWtFyAhsHrRZ115QhE-iUk5OA6itH9O1izoQX_8S7YYvUUoCjPlER6-muqiTmJVRAUE6WzrU
references:
- https://www.ddpoc.com/DVB-2021-2777.html
---

# HIKVISION 视频编码设备接入网关 showFile.php任意文件下载

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9TRH6v-M__OYzupryJdRYpBGnqXI0kZdZ5QR2EVhfmsrN3_9Dp_qmotyFvegWtFyAhsHrRZ115QhE-iUk5OA6itH9O1izoQX_8S7YYvUUoCjPlER6-muqiTmJVRAUE6WzrU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件下载
- **影响产品**：HIKVISION
- **收录日期**：2021-09-09
- **PoC 状态**：Not yet public

## 描述

海康威视视频接入网关系统在页面/serverLog/showFile.php的参数fileName过滤不当，导致存在任意文件下载漏洞，可被利用获取系统的敏感文件信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2777.html
