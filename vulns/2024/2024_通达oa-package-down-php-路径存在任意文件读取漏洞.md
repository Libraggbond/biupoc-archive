---
title: 通达OA /package/down.php 路径存在任意文件读取漏洞
cve: ''
severity: 中危
type: 文件读取
vendor: 通达
product: 通达OA
published: '2024-01-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9nTJ01eMTGaSzPTYiY9svXXlfEMr9YVOERk-qH3cUGaFCQCSEcTYtrNO60HfLAu1XXnRTeELj_JTN7u9rs0eyHcaZoSbrTgokuZfW3n0DStWukn8X5wvna7G
references:
- https://stack.chaitin.com/vuldb/detail/80fee421-1e80-47a3-905f-7765a92f32b4
---

# 通达OA /package/down.php 路径存在任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9nTJ01eMTGaSzPTYiY9svXXlfEMr9YVOERk-qH3cUGaFCQCSEcTYtrNO60HfLAu1XXnRTeELj_JTN7u9rs0eyHcaZoSbrTgokuZfW3n0DStWukn8X5wvna7G) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：文件读取
- **影响产品**：通达OA
- **收录日期**：2024-01-18
- **PoC 状态**：Not yet public

## 描述

通达OA低于11.09版本的down.php 接口未过滤用户传入的参数，导致攻击者可跨越目录，从而实现任意文件下载

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/80fee421-1e80-47a3-905f-7765a92f32b4
