---
title: 全行业小程序运营系统 /api/wxapps/wxupimg 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 全行业小程序运营系统
published: '2024-10-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/pPd0_qy-CA38Xu0oSpF0M7u_H2HivsEXDk61n7Mds19wgU8ZKNmUzIP7vZFDKOSCimxQr-Pm9Ye8CM6LGskxKHm0iIEXyfBDc_xtxpn8B8pzJ9M7qgncyO6oHNsHjgU1
references: []
---

# 全行业小程序运营系统 /api/wxapps/wxupimg 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pPd0_qy-CA38Xu0oSpF0M7u_H2HivsEXDk61n7Mds19wgU8ZKNmUzIP7vZFDKOSCimxQr-Pm9Ye8CM6LGskxKHm0iIEXyfBDc_xtxpn8B8pzJ9M7qgncyO6oHNsHjgU1) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：全行业小程序运营系统
- **收录日期**：2024-10-18
- **PoC 状态**：Not yet public

## 描述

全行业小程序运营系统是一个无需编程，各行业模版直接套用，一键生成，轻松搭建小程序，界面自由DIY，同步实时预览，可视化操作让您所见即所得，随心打造个性小程序。&nbsp;接口位于/api/controller/Wxapps.php控制器的wxupimg方法使用ThinkPHP原生上传函数 file() 上传文件，且未有过滤，导致漏洞产生。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
