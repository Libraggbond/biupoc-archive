---
title: 福建科立讯通信指挥调度管理平台 /api/client/conference/invite_one_member.php 命令执行漏洞
cve: ''
severity: 高危
type: AI,命令执行
vendor: ''
product: 福建科立讯通信指挥调度管理平台
published: '2025-04-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gHdVrYJQGGaShzLKnmJJkGznDfC2O9SAPfF9Qz_fchS5K0rqRLWgRP7IbOLUipBsXiogVx0YuRG-krsGqb-P7n4vm2e6Kbdkv-psB3vXOuE8ASlfzCt7XSD57Wnz442AaeuTTT58n9dAHjhvEtNVPq8t_MqGeJIuuPCRmfcnq6kjFlowNmBugQ
references:
- https://cn-sec.com/archives/2413742.html
- https://cn-sec.com/archives/2259764.html
- https://cn-sec.com/archives/2627234.html
- https://cn-sec.com/archives/2993130.html
- https://cloud.tencent.com/developer/article/2440967
- https://mrxn.net/jswz/custom-zx-upload-rce.html
- https://github.com/adysec/POC
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://blog.csdn.net/qq_39894062/article/details/137023711
- https://www.scribd.com/document/886998583/Hw2024-08-06-%E5%BE%AE%E6%AD%A5%E9%AA%8C%E7%9C%9F%E6%BC%8F%E6%B4%9E%E6%83%85%E6%8A%A5%E5%90%88%E9%9B%86
---

# 福建科立讯通信指挥调度管理平台 /api/client/conference/invite_one_member.php 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gHdVrYJQGGaShzLKnmJJkGznDfC2O9SAPfF9Qz_fchS5K0rqRLWgRP7IbOLUipBsXiogVx0YuRG-krsGqb-P7n4vm2e6Kbdkv-psB3vXOuE8ASlfzCt7XSD57Wnz442AaeuTTT58n9dAHjhvEtNVPq8t_MqGeJIuuPCRmfcnq6kjFlowNmBugQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：AI,命令执行
- **影响产品**：福建科立讯通信指挥调度管理平台
- **收录日期**：2025-04-03
- **PoC 状态**：Not yet public

## 描述

福建科立讯通信指挥调度管理平台是一个专门针对通信行业的管理平台。该平台的 invite_one_member.php 文件存在SQL注入漏洞，攻击者除了可以利用 SQL 注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况下可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/2413742.html
- https://cn-sec.com/archives/2259764.html
- https://cn-sec.com/archives/2627234.html
- https://cn-sec.com/archives/2993130.html
- https://cloud.tencent.com/developer/article/2440967
- https://mrxn.net/jswz/custom-zx-upload-rce.html
- https://github.com/adysec/POC
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://blog.csdn.net/qq_39894062/article/details/137023711
- https://www.scribd.com/document/886998583/Hw2024-08-06-%E5%BE%AE%E6%AD%A5%E9%AA%8C%E7%9C%9F%E6%BC%8F%E6%B4%9E%E6%83%85%E6%8A%A5%E5%90%88%E9%9B%86
