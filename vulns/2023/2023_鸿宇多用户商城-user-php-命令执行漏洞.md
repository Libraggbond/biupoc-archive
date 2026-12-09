---
title: 鸿宇多用户商城 user.php 命令执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: 鸿宇多用户商城
published: '2023-10-11 16:57:50'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/k--VxYanrEtm7mBxJCpLg0MkN9eRsD8nglJayVM_rU1m-YOfVUekMj-Qd-DzrakuWV5BpIEWVuhNTeT4FZlwSR4gIoQDov0Dz6ZVPw
references:
- https://www.ddpoc.com/DVB-2021-3095.html
- https://stack.chaitin.com/poc/detail/4247
- https://stack.chaitin.com/poc/detail/3652
- https://gryffinbit.top/2023/10/20/%E5%86%99PHP%E7%AB%99%E7%9A%84exp%E6%97%B6%E9%81%87%E5%88%B0%E7%9A%84%E9%97%AE%E9%A2%98%E6%80%BB%E7%BB%93/
- https://cn-sec.com/archives/tag/%E9%B8%BF%E5%AE%87%E5%A4%9A%E7%94%A8%E6%88%B7%E5%95%86%E5%9F%8E
- https://github.com/Nriver/wy876-POC
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://blog.csdn.net/qq_48985780/article/details/121636430
---

# 鸿宇多用户商城 user.php 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/k--VxYanrEtm7mBxJCpLg0MkN9eRsD8nglJayVM_rU1m-YOfVUekMj-Qd-DzrakuWV5BpIEWVuhNTeT4FZlwSR4gIoQDov0Dz6ZVPw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：鸿宇多用户商城
- **收录日期**：2023-10-11 16:57:50
- **PoC 状态**：Not yet public

## 描述

鸿宇多用户商城 user.php 存在任意命令执行漏洞，攻击者可利用该漏洞获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-3095.html
- https://stack.chaitin.com/poc/detail/4247
- https://stack.chaitin.com/poc/detail/3652
- https://gryffinbit.top/2023/10/20/%E5%86%99PHP%E7%AB%99%E7%9A%84exp%E6%97%B6%E9%81%87%E5%88%B0%E7%9A%84%E9%97%AE%E9%A2%98%E6%80%BB%E7%BB%93/
- https://cn-sec.com/archives/tag/%E9%B8%BF%E5%AE%87%E5%A4%9A%E7%94%A8%E6%88%B7%E5%95%86%E5%9F%8E
- https://github.com/Nriver/wy876-POC
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://blog.csdn.net/qq_48985780/article/details/121636430
