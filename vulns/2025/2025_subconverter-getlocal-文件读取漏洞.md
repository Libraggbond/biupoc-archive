---
title: subconverter /getlocal 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: subconverter
published: '2025-05-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/_-7F1XA5bVrOmVbNzbnsdoYx4R4nxLIfn83e5DLjfYfiCvkyi9ywIeLpdrelaUZ79djO4-mJb5FcDDWdz-2lVTWbIjc
references:
- https://github.com/tindy2013/subconverter/issues/845
- https://redshome.top/posts/2023-10-07-%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90or%E5%88%86%E4%BA%ABsubconverter%E8%AE%A2%E9%98%85%E8%BD%AC%E6%8D%A2%E6%9C%8D%E5%8A%A1%E6%BC%8F%E6%B4%9E/
- https://blog.wm-team.cn/index.php/archives/72/
- https://rce.moe/2022/08/23/WMCTF-2022-WRITEUP/
- https://linux.do/t/topic/693007
- https://www.youtube.com/watch?v=FclVhxp1g0Y
- https://gist.github.com/CwithW/01a726e5af709655d6ee0b2067cdae03
---

# subconverter /getlocal 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/_-7F1XA5bVrOmVbNzbnsdoYx4R4nxLIfn83e5DLjfYfiCvkyi9ywIeLpdrelaUZ79djO4-mJb5FcDDWdz-2lVTWbIjc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：subconverter
- **收录日期**：2025-05-30
- **PoC 状态**：Not yet public

## 描述

Subconverter 是一款开源的订阅链接转换工具，主要用于将不同协议或格式的代理订阅链接（如 Clash、Surge、Quantumult X、V2Ray 等）进行互相转换，并支持合并多个订阅源、自定义规则过滤节点、生成适配不同客户端的配置文件。其核心功能是解决多平台、多设备间订阅格式不兼容的问题，提升用户管理代理订阅的效率。/getlocal 路径下存在任意文件读取漏洞，攻击者可以利用该漏洞读取系统中的任意文件，可能导致敏感信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/tindy2013/subconverter/issues/845
- https://redshome.top/posts/2023-10-07-%E6%BC%8F%E6%B4%9E%E5%88%86%E6%9E%90or%E5%88%86%E4%BA%ABsubconverter%E8%AE%A2%E9%98%85%E8%BD%AC%E6%8D%A2%E6%9C%8D%E5%8A%A1%E6%BC%8F%E6%B4%9E/
- https://blog.wm-team.cn/index.php/archives/72/
- https://rce.moe/2022/08/23/WMCTF-2022-WRITEUP/
- https://linux.do/t/topic/693007
- https://www.youtube.com/watch?v=FclVhxp1g0Y
- https://gist.github.com/CwithW/01a726e5af709655d6ee0b2067cdae03
