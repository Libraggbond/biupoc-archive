---
title: 闪灵cms weixin.php 存在sql注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 闪灵cms
published: '2024-06-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zGnEL-jaSxSGF4vIM2PKxH10YDqe3IXZC_Ji07y4gRye4AykW8AB9HuivpU2GHI5Tx5YXSFUhnqmZWckTxVL-B-yuNRH
references:
- https://www.ddpoc.com/DVB-2024-7323.html
---

# 闪灵cms weixin.php 存在sql注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zGnEL-jaSxSGF4vIM2PKxH10YDqe3IXZC_Ji07y4gRye4AykW8AB9HuivpU2GHI5Tx5YXSFUhnqmZWckTxVL-B-yuNRH) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：闪灵cms
- **收录日期**：2024-06-21
- **PoC 状态**：Not yet public

## 描述

闪灵CMS企业建站系统是淄博闪灵网络科技有限公司开发的一款专门为企业建站提供解决方案的产品，前端模板样式主打HTML5模板，以动画效果好、页面流畅、响应式布局为特色。由于该应用对前端传入的SQL查询字符串未进行有效过滤，直接拼接进入SQL语句中，造成SQL注入，攻击者可利用SQL注入获取管理员账号，或直接写入webshell，从而控制服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-7323.html
