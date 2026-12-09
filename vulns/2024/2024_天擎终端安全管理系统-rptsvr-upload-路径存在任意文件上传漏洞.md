---
title: 天擎终端安全管理系统 /rptsvr/upload 路径存在任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 天擎终端安全管理系统
published: '2024-02-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/28lhHQSvvVfibAbLa5X76qCOMzKznuPaVnyTwcG5vvhZUqggwbOF3vdKN8goUEJS4YPzaK_kNAIxYaiahmLj3Bqs_RPY_puTgqGfQ7OIYMWY0ouBgTr1NZLHfdoA3bG8SWm73RW6w25OF-wgbA
references:
- https://blog.csdn.net/qq_36618918/article/details/135652094
- https://github.com/AboSteam/POPC/blob/main/%E5%A5%87%E5%AE%89%E4%BF%A1%E5%A4%A9%E6%93%8Erptsvr%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0.md
- https://blog.csdn.net/maxiluo/article/details/135865584
- https://cn-sec.com/archives/2421288.html
- https://blog.csdn.net/cherry/article/details/152297082
- https://cn-sec.com/archives/2429762.html
- https://blog.csdn.net/weixin_43567873/article/details/137382300
- https://cn-sec.com/archives/2417122.html
- https://mcp.csdn.net/6915465e5511483559e9cece.html
- https://blog.csdn.net/pink/article/details/155041928
---

# 天擎终端安全管理系统 /rptsvr/upload 路径存在任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/28lhHQSvvVfibAbLa5X76qCOMzKznuPaVnyTwcG5vvhZUqggwbOF3vdKN8goUEJS4YPzaK_kNAIxYaiahmLj3Bqs_RPY_puTgqGfQ7OIYMWY0ouBgTr1NZLHfdoA3bG8SWm73RW6w25OF-wgbA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：天擎终端安全管理系统
- **收录日期**：2024-02-20
- **PoC 状态**：Not yet public

## 描述

天擎终端安全管理系统`<=V6.7.0.4130` 版本的rptsvr接口存在任意文件上传漏洞，可上传恶意至服务器，执行脚本文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/qq_36618918/article/details/135652094
- https://github.com/AboSteam/POPC/blob/main/%E5%A5%87%E5%AE%89%E4%BF%A1%E5%A4%A9%E6%93%8Erptsvr%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0.md
- https://blog.csdn.net/maxiluo/article/details/135865584
- https://cn-sec.com/archives/2421288.html
- https://blog.csdn.net/cherry/article/details/152297082
- https://cn-sec.com/archives/2429762.html
- https://blog.csdn.net/weixin_43567873/article/details/137382300
- https://cn-sec.com/archives/2417122.html
- https://mcp.csdn.net/6915465e5511483559e9cece.html
- https://blog.csdn.net/pink/article/details/155041928
