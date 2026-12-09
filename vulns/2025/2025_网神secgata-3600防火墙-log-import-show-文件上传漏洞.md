---
title: 网神SecGata 3600防火墙 log_import_show 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 网神SecGata
published: '2025-02-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/A6BjsZjPyneT-Kxihjzq4wvhMPbTAc9U6CueLmLXXFraw67jk57GyJMRuyUEAGrV0CZR5XWsdcQoMIadrk2DMc8fbDHk8jS3zfc8BJ95Cs9Ag98iU8rWDEU
references:
- https://github.com/zan8in/pocwiki/blob/main/%E7%BD%91%E7%A5%9E%E9%98%B2%E7%81%AB%E5%A2%99_app_av_import_save%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://huaweicloud.csdn.net/64f97f2587b26b6585a1e7d8.html
- https://www.cnblogs.com/pursue-security/p/17664417.html
- https://www.ddpoc.com/DVB-2024-6012.html
- https://github.com/Sec-Fork/POC-eeee/blob/main/wpoc/%E7%BD%91%E7%A5%9E/%E7%BD%91%E7%A5%9ESecGate%203600%20%E9%98%B2%E7%81%AB%E5%A2%99sys_hand_upfile%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/weixin_43567873/article/details/137401010
- https://blog.csdn.net/weixin_48539059/article/details/134871696
- https://blog.csdn.net/2401_84300128/article/details/138430223
---

# 网神SecGata 3600防火墙 log_import_show 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/A6BjsZjPyneT-Kxihjzq4wvhMPbTAc9U6CueLmLXXFraw67jk57GyJMRuyUEAGrV0CZR5XWsdcQoMIadrk2DMc8fbDHk8jS3zfc8BJ95Cs9Ag98iU8rWDEU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：网神SecGata
- **收录日期**：2025-02-10
- **PoC 状态**：Not yet public

## 描述

网神SecGate3600是一款防火墙产品，可为用户提供多种、多层次安全防御，保护网络免受各类威胁，具有高性能的网络处理能力。网神SecGate 3600 log_import_show 存在文件上传漏洞，攻击者上传恶意文件到目标系统，可能导致远程执行恶意代码、传播恶意软件、窃取敏感信息，甚至获取对系统的完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/zan8in/pocwiki/blob/main/%E7%BD%91%E7%A5%9E%E9%98%B2%E7%81%AB%E5%A2%99_app_av_import_save%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://huaweicloud.csdn.net/64f97f2587b26b6585a1e7d8.html
- https://www.cnblogs.com/pursue-security/p/17664417.html
- https://www.ddpoc.com/DVB-2024-6012.html
- https://github.com/Sec-Fork/POC-eeee/blob/main/wpoc/%E7%BD%91%E7%A5%9E/%E7%BD%91%E7%A5%9ESecGate%203600%20%E9%98%B2%E7%81%AB%E5%A2%99sys_hand_upfile%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/weixin_43567873/article/details/137401010
- https://blog.csdn.net/weixin_48539059/article/details/134871696
- https://blog.csdn.net/2401_84300128/article/details/138430223
