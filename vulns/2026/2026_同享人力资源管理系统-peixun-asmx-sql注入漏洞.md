---
title: 同享人力资源管理系统 PeiXun.asmx SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 同享人力资源管理系统PeiXun
published: '2026-05-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nbmln1KArSkfV9-gCq-xJp2dhcLJvqXRhviuIcdAJUOSKwPcNmIAL-kDNG7vPohINCtfLkFiFhAQPmxJ8GX9yOqtMfBZyfByeNlZFSbauV5kM2xziw
references:
- https://www.oscs1024.com/hd/MPS-4wxn-zd37
- https://www.gm7.org/archives/97699
- https://cn-sec.com/archives/5220454.html
- https://mp.weixin.qq.com/s/THOGDCE80d2RQwDMixwQwQ
- https://cn-sec.com/archives/tag/%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0
- https://blog.csdn.net/weixin_45790890/article/details/141137476
---

# 同享人力资源管理系统 PeiXun.asmx SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nbmln1KArSkfV9-gCq-xJp2dhcLJvqXRhviuIcdAJUOSKwPcNmIAL-kDNG7vPohINCtfLkFiFhAQPmxJ8GX9yOqtMfBZyfByeNlZFSbauV5kM2xziw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：同享人力资源管理系统PeiXun
- **收录日期**：2026-05-09
- **PoC 状态**：Not yet public

## 描述

同享人力资源管理系统 TXEHR V15 PeiXun.asmx 接口处存在SQL注入漏洞，攻击者除了可以利用 SQL注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.oscs1024.com/hd/MPS-4wxn-zd37
- https://www.gm7.org/archives/97699
- https://cn-sec.com/archives/5220454.html
- https://mp.weixin.qq.com/s/THOGDCE80d2RQwDMixwQwQ
- https://cn-sec.com/archives/tag/%E6%BC%8F%E6%B4%9E%E5%A4%8D%E7%8E%B0
- https://blog.csdn.net/weixin_45790890/article/details/141137476
