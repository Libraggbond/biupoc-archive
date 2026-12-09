---
title: 碧海威L7云路由无线运营版 confirm.php 远程代码注入漏洞
cve: ''
severity: 中危
type: Injection
vendor: ''
product: 碧海威L7云路由无线运营版
published: '2024-07-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1VycBZcHbrMZS99dwtirG4LU2kbtl1gkhqplqWs16mhypuA9iNNiP6kCRrFtYG1Z5b7Lcs_JtwmVnQfN4FyL_zMam4WlnYDha10B7TRxT7qW-C1F7J32OT64Ln-dg_Fc-she
references:
- https://www.secevery.com/toBugInfo?id=1806106637656825857
- https://blog.csdn.net/weixin_43167326/article/details/139956367
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%A2%A7%E6%B5%B7%E5%A8%81/%E7%A2%A7%E6%B5%B7%E5%A8%81L7%E4%BA%A7%E5%93%81confirm%E5%AD%98%E5%9C%A8%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2902637.html
- https://github.com/adminlove520/vulnerability/blob/main/B9-1%E7%A2%A7%E6%B5%B7%E5%A8%81-L7%E4%BA%91%E8%B7%AF%E7%94%B1%E6%97%A0%E7%BA%BF%E8%BF%90%E8%90%A5%E7%89%88-RCE.pdf
- https://k0u1g.cn/VulnLib/%E6%BC%8F%E6%B4%9E%E5%BA%932024.html#碧海威-l7-%E4%BA%91%E8%B7%AF%E6%97%A0%E7%BA%BF%E8%BF%90%E8%90%A5%E7%89%88confirm-php-jumper-php%E5%91%BD%E4%BB%A4%E6%B4%9E%E6%BC%8F%E6%B4%9E%E6%BC%8F%E6%B4%9E%E5%91%BD%E4%BB%A4%E6%BC%8F%E6%B4%9E
---

# 碧海威L7云路由无线运营版 confirm.php 远程代码注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1VycBZcHbrMZS99dwtirG4LU2kbtl1gkhqplqWs16mhypuA9iNNiP6kCRrFtYG1Z5b7Lcs_JtwmVnQfN4FyL_zMam4WlnYDha10B7TRxT7qW-C1F7J32OT64Ln-dg_Fc-she) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Injection
- **影响产品**：碧海威L7云路由无线运营版
- **收录日期**：2024-07-04
- **PoC 状态**：Not yet public

## 描述

碧海威L7云路由无线运营版存在远程代码注入漏洞，此漏洞是confirm.php对用户输入的数据缺乏校验导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1806106637656825857
- https://blog.csdn.net/weixin_43167326/article/details/139956367
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%A2%A7%E6%B5%B7%E5%A8%81/%E7%A2%A7%E6%B5%B7%E5%A8%81L7%E4%BA%A7%E5%93%81confirm%E5%AD%98%E5%9C%A8%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2902637.html
- https://github.com/adminlove520/vulnerability/blob/main/B9-1%E7%A2%A7%E6%B5%B7%E5%A8%81-L7%E4%BA%91%E8%B7%AF%E7%94%B1%E6%97%A0%E7%BA%BF%E8%BF%90%E8%90%A5%E7%89%88-RCE.pdf
- https://k0u1g.cn/VulnLib/%E6%BC%8F%E6%B4%9E%E5%BA%932024.html#碧海威-l7-%E4%BA%91%E8%B7%AF%E6%97%A0%E7%BA%BF%E8%BF%90%E8%90%A5%E7%89%88confirm-php-jumper-php%E5%91%BD%E4%BB%A4%E6%B4%9E%E6%BC%8F%E6%B4%9E%E6%BC%8F%E6%B4%9E%E5%91%BD%E4%BB%A4%E6%BC%8F%E6%B4%9E
