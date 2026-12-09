---
title: 神州数码DCME-320 /dcmecloud/phpinfo.php 信息泄露漏洞
cve: ''
severity: 低危
type: 信息泄露,AI
vendor: 神州数码
product: 神州数码DCME-320
published: '2025-04-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/G58Q1YnkK_8LmK5JbGBjt1vryxZk3j_hmKTKbj41Bu2DEnq9BL9ghYiHySceL--NhIqVrGLPPz7Aukywi-hldqD3iqLRmqOHYFEfhHb8Q1sLbxzjZzEUU28
references:
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.gm7.org/archives/32778
- https://avd.aliyun.com/detail?id=AVD-2024-42905
- https://www.dcnetworks.com.cn/gonggao1/881.html
- https://cn-sec.com/archives/3555544.html
---

# 神州数码DCME-320 /dcmecloud/phpinfo.php 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/G58Q1YnkK_8LmK5JbGBjt1vryxZk3j_hmKTKbj41Bu2DEnq9BL9ghYiHySceL--NhIqVrGLPPz7Aukywi-hldqD3iqLRmqOHYFEfhHb8Q1sLbxzjZzEUU28) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：信息泄露,AI
- **影响产品**：神州数码DCME-320
- **收录日期**：2025-04-25
- **PoC 状态**：Not yet public

## 描述

神州数码&nbsp;DCME-320多核出口网关是采用MIPS 64位多核高性能处理器，结合专用ASIC交换芯片，针对多用户数、多流量、多业务种类的业务需求而推出的新一代高性能互联网出口网关。神州数码 DCME - 320&nbsp;DCME - 320 存在信息泄露漏洞，攻击者可以通过访问路径 /dcmecloud/phpinfo.php 读取到服务器的敏感信息，例如 PHP 配置信息、环境变量等。这可能导致信息泄露，并为进一步的攻击提供便利。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.gm7.org/archives/32778
- https://avd.aliyun.com/detail?id=AVD-2024-42905
- https://www.dcnetworks.com.cn/gonggao1/881.html
- https://cn-sec.com/archives/3555544.html
