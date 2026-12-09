---
title: 瑞斯康达智能网关 /vpn/list_ip_network.php 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行
vendor: ''
product: 瑞斯康达智能网关
published: '2025-02-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-rqH_5AtTZqCURW7Z8k2kzfi4jvYkv3dhwJlAxw8BHeQKeCwXw-uwigieTTnzvsEWcXl89Dy1QxSC-FYE0Zsy-5lIQaeHLk7uT1SHkV5m8IzUOIqvDoT8k-CZEXZV2A
references:
- https://cn-sec.com/archives/3576235.html
- https://www.ddpoc.com/DVB-2024-8042.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%91%9E%E6%96%AF%E5%BA%B7%E8%BE%BE/%E7%91%9E%E6%96%AF%E5%BA%B7%E8%BE%BE%E5%A4%9A%E4%B8%9A%E5%8A%A1%E6%99%BA%E8%83%BD%E7%BD%91%E5%85%B3list_service_manage.php%E5%AD%98%E5%9C%A8%E6%9C%AA%E6%8E%88%E6%9D%83%E5%91%BD%E4%BB%A4%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/Sec-Fork/POC-20240918/blob/main/%E7%91%9E%E6%96%AF%E5%BA%B7%E8%BE%BE/%E7%91%9E%E6%96%AF%E5%BA%B7%E8%BE%BE-%E5%A4%9A%E4%B8%9A%E5%8A%A1%E6%99%BA%E8%83%BD%E7%BD%91%E5%85%B3-RCE.md
- https://blog.csdn.net/qq_55213436/article/details/142215245
- https://cn-sec.com/archives/3147871.html
- https://github.com/adysec/POC/blob/main/wpoc/RAISECOM%E7%BD%91%E5%85%B3%E8%AE%BE%E5%A4%87/RAISECOM%E7%BD%91%E5%85%B3%E8%AE%BE%E5%A4%87list_base_config.php%E5%AD%98%E5%9C%A8%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3079738.html
- https://blog.csdn.net/qq_48368964/article/details/141335098
- https://idocdown.com/app/articles/blogs/detail/16641
---

# 瑞斯康达智能网关 /vpn/list_ip_network.php 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-rqH_5AtTZqCURW7Z8k2kzfi4jvYkv3dhwJlAxw8BHeQKeCwXw-uwigieTTnzvsEWcXl89Dy1QxSC-FYE0Zsy-5lIQaeHLk7uT1SHkV5m8IzUOIqvDoT8k-CZEXZV2A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行
- **影响产品**：瑞斯康达智能网关
- **收录日期**：2025-02-08
- **PoC 状态**：Not yet public

## 描述

瑞斯康达智能网关是一款提供多种网络管理功能和服务的智能网关设备。其 /vpn/list_ip_network.php 接口存在命令执行漏洞，攻击者可以利用该漏洞在目标服务器上执行任意系统命令，可能导致服务器被完全控制，敏感数据泄露或服务中断。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/3576235.html
- https://www.ddpoc.com/DVB-2024-8042.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%91%9E%E6%96%AF%E5%BA%B7%E8%BE%BE/%E7%91%9E%E6%96%AF%E5%BA%B7%E8%BE%BE%E5%A4%9A%E4%B8%9A%E5%8A%A1%E6%99%BA%E8%83%BD%E7%BD%91%E5%85%B3list_service_manage.php%E5%AD%98%E5%9C%A8%E6%9C%AA%E6%8E%88%E6%9D%83%E5%91%BD%E4%BB%A4%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/Sec-Fork/POC-20240918/blob/main/%E7%91%9E%E6%96%AF%E5%BA%B7%E8%BE%BE/%E7%91%9E%E6%96%AF%E5%BA%B7%E8%BE%BE-%E5%A4%9A%E4%B8%9A%E5%8A%A1%E6%99%BA%E8%83%BD%E7%BD%91%E5%85%B3-RCE.md
- https://blog.csdn.net/qq_55213436/article/details/142215245
- https://cn-sec.com/archives/3147871.html
- https://github.com/adysec/POC/blob/main/wpoc/RAISECOM%E7%BD%91%E5%85%B3%E8%AE%BE%E5%A4%87/RAISECOM%E7%BD%91%E5%85%B3%E8%AE%BE%E5%A4%87list_base_config.php%E5%AD%98%E5%9C%A8%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3079738.html
- https://blog.csdn.net/qq_48368964/article/details/141335098
- https://idocdown.com/app/articles/blogs/detail/16641
