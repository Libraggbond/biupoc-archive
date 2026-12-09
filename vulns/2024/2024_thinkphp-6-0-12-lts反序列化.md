---
title: ThinkPHP 6.0.12 LTS反序列化
cve: ''
severity: 高危
type: 远程命令执行
vendor: php
product: PHP
published: '2024-03-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SO4iHsoo23knzw-YXF2Rq7XimdA-XxwzUP6eh-n8gzJF4Qn54EwsIwfYna27rhEiaMVF_3sy_u8
references:
- https://www.ddpoc.com/DVB-2024-6562.html
---

# ThinkPHP 6.0.12 LTS反序列化

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SO4iHsoo23knzw-YXF2Rq7XimdA-XxwzUP6eh-n8gzJF4Qn54EwsIwfYna27rhEiaMVF_3sy_u8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：PHP
- **收录日期**：2024-03-26
- **PoC 状态**：Not yet public

## 描述

ThinkPHP 是一个快速、简单的面向对象的轻量级 PHP开发框架，创立于2006年初，遵循Apache2开源协议发布，是为了敏捷WEB应用开发和简化企业应用开发而诞生的。在其6.0.13版本及以前，存在一处本地文件包含漏洞。当多语言特性被开启时，攻击者可以使用lang参数来包含任意PHP文件，虽然只能包含本地PHP文件，但在开启了register_argc_argv且安装了pcel/pear的环境下，可以包含/usr/local/lib/php/pearcmd.php并写入任意文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6562.html
