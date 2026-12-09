---
title: 国威HB1910数字程控电话交换机 /modules/ping/generate.php 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: ''
product: 国威HB1910数字程控电话交换机
published: '2024-12-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/OzOD_aTGLd4rm7CSwqaQwMvSRkbBqghO0FsAMchv8TODaX5BPYB5dMMbScMiqHcEzYc0wXTuSQJiumrTlIDBu2fp-k3Ip7Yt97Vp21INPxP4q3YCS7NfHJFwouvtQHU8zf9I_d24oWprirdAAu2tTQ
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B7%B1%E5%9C%B3%E5%9B%BD%E5%A8%81%E7%94%B5%E5%AD%90/%E5%9B%BD%E5%A8%81HB1910%E6%95%B0%E5%AD%97%E7%A8%8B%E6%8E%A7%E7%94%B5%E8%AF%9D%E4%BA%A4%E6%8D%A2%E6%9C%BAgenerate.php%E6%9C%AA%E6%8E%88%E6%9D%83RCE%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3541682.html
- https://ddpoc.com/DVB-2024-8588.html
- https://github.com/Nriver/wy876-POC
- https://www.gm7.org/archives/32778
- https://gitea.com/Run0nceEx/POC
- https://blog.csdn.net/weixin_45790890/article/details/141257063
- https://blog.csdn.net/qq_48368964/article/details/141335098
---

# 国威HB1910数字程控电话交换机 /modules/ping/generate.php 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/OzOD_aTGLd4rm7CSwqaQwMvSRkbBqghO0FsAMchv8TODaX5BPYB5dMMbScMiqHcEzYc0wXTuSQJiumrTlIDBu2fp-k3Ip7Yt97Vp21INPxP4q3YCS7NfHJFwouvtQHU8zf9I_d24oWprirdAAu2tTQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：国威HB1910数字程控电话交换机
- **收录日期**：2024-12-20
- **PoC 状态**：Not yet public

## 描述

国威HB1910数字程控电话交换机是一款功能强大的通信设备，广泛应用于企业办公、酒店前台和监控管理中心等场合。其 generate.php 接口存在远程命令执行漏洞，未经身份验证的攻击者可以通过该接口发送恶意请求，执行任意命令，甚至写入webshell后门文件，从而获取服务器权限，可能导致敏感信息泄露、系统被完全控制等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B7%B1%E5%9C%B3%E5%9B%BD%E5%A8%81%E7%94%B5%E5%AD%90/%E5%9B%BD%E5%A8%81HB1910%E6%95%B0%E5%AD%97%E7%A8%8B%E6%8E%A7%E7%94%B5%E8%AF%9D%E4%BA%A4%E6%8D%A2%E6%9C%BAgenerate.php%E6%9C%AA%E6%8E%88%E6%9D%83RCE%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3541682.html
- https://ddpoc.com/DVB-2024-8588.html
- https://github.com/Nriver/wy876-POC
- https://www.gm7.org/archives/32778
- https://gitea.com/Run0nceEx/POC
- https://blog.csdn.net/weixin_45790890/article/details/141257063
- https://blog.csdn.net/qq_48368964/article/details/141335098
