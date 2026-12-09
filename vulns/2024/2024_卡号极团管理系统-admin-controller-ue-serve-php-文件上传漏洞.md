---
title: 卡号极团管理系统 /admin/controller/ue_serve.php 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 卡号极团
published: '2024-11-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/sOpXVOIiMSzgFT1zxOu_KANO6RnmAx4KGFZNL69vuhNhlL_K14o48Efur11--_8EfgcqazWHA1VJUA1mNZYZoxZ51RK6A5J_y9AiS5uZQ7cVas0PsTnis6szr6VEgFHhWr7RQJg
references: []
---

# 卡号极团管理系统 /admin/controller/ue_serve.php 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/sOpXVOIiMSzgFT1zxOu_KANO6RnmAx4KGFZNL69vuhNhlL_K14o48Efur11--_8EfgcqazWHA1VJUA1mNZYZoxZ51RK6A5J_y9AiS5uZQ7cVas0PsTnis6szr6VEgFHhWr7RQJg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：卡号极团
- **收录日期**：2024-11-08
- **PoC 状态**：Not yet public

## 描述

号卡极团分销管理系统，同步对接多平台，同步订单信息，支持敢探号一键上架，首页多套U+商品下单页多套模板，订单查询支持实时物流信息、支持代理商自定义域名、泛域名绑定，内置敢探号、172平台、号氪云平台第三方接口以及号卡网同系统对接。号卡极团分销管理系统 ue serve.php 存在任意文件上传漏洞，未经身份攻击者可通过该漏洞在服务器端任意执行代码，写入后门，获取服务器权限，进而控制整个 web 服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
