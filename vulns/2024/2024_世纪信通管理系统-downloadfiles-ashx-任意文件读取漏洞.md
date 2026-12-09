---
title: 世纪信通管理系统 DownLoadFiles.ashx 任意文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: 世纪信通管理系统
published: '2024-05-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/MYnr-DNUuRTaqUn3e_HhTTsDp10XGwdyd-T6xmd5LyQGxtO4l567aTWGUhWdoGtWXyyXzjRuDaSBo9v3hWAdAOeGevKF3BXPiDwMy03IXDGayu2Isal9pOKHDereQ1U
references:
- https://github.com/admin772/POC
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%96%E7%BA%AA%E4%BF%A1%E9%80%9A%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%B8%96%E7%BA%AA%E4%BF%A1%E9%80%9A%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FDownLoadFiles.ashx%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96.md
- https://cn-sec.com/archives/2683287.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.gitlink.org.cn/dnrops/2024-POC
---

# 世纪信通管理系统 DownLoadFiles.ashx 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MYnr-DNUuRTaqUn3e_HhTTsDp10XGwdyd-T6xmd5LyQGxtO4l567aTWGUhWdoGtWXyyXzjRuDaSBo9v3hWAdAOeGevKF3BXPiDwMy03IXDGayu2Isal9pOKHDereQ1U) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：世纪信通管理系统
- **收录日期**：2024-05-17
- **PoC 状态**：Not yet public

## 描述

世纪信通管理系统DownLoadFiles.ashx存在任意文件读取漏洞,文件读取漏洞是指攻击者通过某种方式获取对系统文件的读取权限，从而访问敏感信息，如配置文件、源代码、用户数据等。这种漏洞通常是由于应用程序未正确实施权限控制或者未对用户输入进行充分过滤和验证导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/admin772/POC
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%96%E7%BA%AA%E4%BF%A1%E9%80%9A%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F/%E4%B8%96%E7%BA%AA%E4%BF%A1%E9%80%9A%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9FDownLoadFiles.ashx%E5%AD%98%E5%9C%A8%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96.md
- https://cn-sec.com/archives/2683287.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.gitlink.org.cn/dnrops/2024-POC
