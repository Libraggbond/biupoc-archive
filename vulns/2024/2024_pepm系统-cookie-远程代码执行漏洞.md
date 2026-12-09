---
title: PEPM系统 Cookie 远程代码执行漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: ''
product: PEPMSYSTEM
published: '2024-08-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/vPLyuWduxAD9WBk5aujqUXOmqA4wwafKLEzWEPJ1DiWMPO1MztymW7Ta5hqjBuP79fs8PypLrCni1SUTp7kfC4QrUUPT
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/PEPM%E7%B3%BB%E7%BB%9F/PEPM%E7%B3%BB%E7%BB%9FCookie%E5%AD%98%E5%9C%A8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E(XVE-2024-16919).md
- https://blog.csdn.net/weixin_48539059/article/details/140963644
- https://ddpoc.com/DVB-2024-7773.html
- http://www.wwlib.cn/index.php/artread/artid/11564.html
- https://www.secevery.com/toBugInfo?id=1810911244530655233
- https://github.com/eeeeeeeeee-code/POC
---

# PEPM系统 Cookie 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vPLyuWduxAD9WBk5aujqUXOmqA4wwafKLEzWEPJ1DiWMPO1MztymW7Ta5hqjBuP79fs8PypLrCni1SUTp7kfC4QrUUPT) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：PEPMSYSTEM
- **收录日期**：2024-08-05
- **PoC 状态**：Not yet public

## 描述

梓川产业基金和项目管理系统的 Cookie 处理模块存在远程代码执行漏洞。未授权的攻击者可以通过构造特定的 Cookie 值，利用系统的 PHP 对象序列化漏洞，在发送 POST 请求时，通过恶意 payload 触发远程代码执行。攻击者可以利用此漏洞在受影响的系统上执行任意命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/PEPM%E7%B3%BB%E7%BB%9F/PEPM%E7%B3%BB%E7%BB%9FCookie%E5%AD%98%E5%9C%A8%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E(XVE-2024-16919).md
- https://blog.csdn.net/weixin_48539059/article/details/140963644
- https://ddpoc.com/DVB-2024-7773.html
- http://www.wwlib.cn/index.php/artread/artid/11564.html
- https://www.secevery.com/toBugInfo?id=1810911244530655233
- https://github.com/eeeeeeeeee-code/POC
