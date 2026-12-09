---
title: 微信公众号小说漫画系统Upload存在任意文件写入漏洞
cve: ''
severity: 高危
type: 任意文件写入
vendor: ''
product: 微信公众号小说漫画系统
published: '2025-02-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/iOmCC6T49Rm6VNnYjW4R-nPa9va5JWAMac8Nv5cdeOVLvev8ohn8yVKu11qy-69bLxcgsg1O83XuaZUhO786nNY5w1k8tKea1NqKpRwGEmRxHd2DoyoC_FSwgyKcYNQp
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%BC%AB%E7%94%BB%E7%B3%BB%E7%BB%9F/%E5%BE%AE%E4%BF%A1%E5%85%AC%E4%BC%97%E5%8F%B7%E5%B0%8F%E8%AF%B4%E6%BC%AB%E7%94%BB%E7%B3%BB%E7%BB%9Ffileupload.php%E5%AD%98%E5%9C%A8%E5%89%8D%E5%8F%B0%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_48368964/article/details/142764225
- https://ddpoc.com/DVB-2025-8816.html
- https://blog.csdn.net/m0_46381222/article/details/143381519
- https://cn-sec.com/archives/3234053.html
- https://cn-sec.com/archives/3237607.html
- https://ddpoc.com/DVB-2024-8280.html
- https://cn-sec.com/archives/3337214.html
- https://github.com/Ice-001/POC-eeeeeeeeee-code
- https://cn-sec.com/archives/3251416.html
---

# 微信公众号小说漫画系统Upload存在任意文件写入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iOmCC6T49Rm6VNnYjW4R-nPa9va5JWAMac8Nv5cdeOVLvev8ohn8yVKu11qy-69bLxcgsg1O83XuaZUhO786nNY5w1k8tKea1NqKpRwGEmRxHd2DoyoC_FSwgyKcYNQp) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件写入
- **影响产品**：微信公众号小说漫画系统
- **收录日期**：2025-02-19
- **PoC 状态**：Not yet public

## 描述

微信公众号小说漫画系统专为微信公众号打造的小说漫画系统源码，集成了小说阅读与漫画功能，助力快速构建个性化阅读平台。该系统前台任意文件写入漏洞，允许攻击者上传恶意文件到服务器，可能导致远程代码执行、网站篡改或其他形式的攻击，严重威胁系统和数据安全。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%BC%AB%E7%94%BB%E7%B3%BB%E7%BB%9F/%E5%BE%AE%E4%BF%A1%E5%85%AC%E4%BC%97%E5%8F%B7%E5%B0%8F%E8%AF%B4%E6%BC%AB%E7%94%BB%E7%B3%BB%E7%BB%9Ffileupload.php%E5%AD%98%E5%9C%A8%E5%89%8D%E5%8F%B0%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_48368964/article/details/142764225
- https://ddpoc.com/DVB-2025-8816.html
- https://blog.csdn.net/m0_46381222/article/details/143381519
- https://cn-sec.com/archives/3234053.html
- https://cn-sec.com/archives/3237607.html
- https://ddpoc.com/DVB-2024-8280.html
- https://cn-sec.com/archives/3337214.html
- https://github.com/Ice-001/POC-eeeeeeeeee-code
- https://cn-sec.com/archives/3251416.html
