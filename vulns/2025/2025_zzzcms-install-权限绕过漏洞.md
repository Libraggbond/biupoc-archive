---
title: ZZZCMS /install/ 权限绕过漏洞
cve: ''
severity: 高危
type: 权限绕过
vendor: zzzcms
product: ZZZCMS
published: '2025-04-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/HyxIrZua8aAyYUmJe3namuT8-jBt-mr2AvdxfeamlRvR1rNaqvYGp7BYFIiZYcEpnciGiydmb5LMpzjtAnY
references:
- https://loli.fj.cn/2024/07/10/zzzcms%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E5%88%A0%E9%99%A4%E6%BC%8F%E6%B4%9E%E5%88%A9%E7%94%A8/
- https://zhuanlan.zhihu.com/p/58909740
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Zzzcms/Zzzcms%201.61%20%E5%90%8E%E5%8F%B0%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://github.com/Threekiii/Awesome-POC
- https://cloud.tencent.com/developer/article/1369318
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Zzcms/Zzcms%202018%20%E6%9C%80%E6%96%B0%E7%89%88%E9%87%8D%E8%A3%85getshell/
---

# ZZZCMS /install/ 权限绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HyxIrZua8aAyYUmJe3namuT8-jBt-mr2AvdxfeamlRvR1rNaqvYGp7BYFIiZYcEpnciGiydmb5LMpzjtAnY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：权限绕过
- **影响产品**：ZZZCMS
- **收录日期**：2025-04-30
- **PoC 状态**：Not yet public

## 描述

ZZZCMS 是一款开源的内容管理系统（CMS），通常用于构建网站、博客或企业门户。它的特点是简洁、易用，适合中小型网站的建设。ZZZCMS 提供了基础的内容发布、页面管理、用户管理等功能，支持主题和插件扩展，允许用户定制网站的外观和功能。由于其开源特性，开发者可以根据需要修改和优化系统源码。&nbsp;zzzcms /install/ 路径存在权限绕过漏洞，用户可在该路径下访问.asp文件获取COOKIE实现登录权限绕过，进入后台查看服务器信息，文件夹信息等。&nbsp;

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://loli.fj.cn/2024/07/10/zzzcms%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E5%88%A0%E9%99%A4%E6%BC%8F%E6%B4%9E%E5%88%A9%E7%94%A8/
- https://zhuanlan.zhihu.com/p/58909740
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Zzzcms/Zzzcms%201.61%20%E5%90%8E%E5%8F%B0%E8%BF%9C%E7%A8%8B%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E/
- https://github.com/Threekiii/Awesome-POC
- https://cloud.tencent.com/developer/article/1369318
- https://wiki.96.mk/Web%E5%AE%89%E5%85%A8/Zzcms/Zzcms%202018%20%E6%9C%80%E6%96%B0%E7%89%88%E9%87%8D%E8%A3%85getshell/
