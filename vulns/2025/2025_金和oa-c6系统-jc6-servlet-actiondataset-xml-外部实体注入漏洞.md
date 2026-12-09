---
title: 金和OA-C6系统 /jc6/servlet/ActionDataSet XML 外部实体注入漏洞
cve: ''
severity: 高危
type: XML外部实体注入,HW-2025
vendor: 金和
product: 金和OA-C6
published: '2025-07-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yl8jfgHlH0Najy9ouVdG1hplepSXOLTQ1UeOctk-GJvZMFJkpQ2nE4lYlaAN4jAcFiis5G-ozlbjmA6ZKeu3cOcjl5dRnlgeLZIDw213gVVWse7WHGY2NAtXPbM77Ed3od1f4w
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA-C6%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3ActionDataSet%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://github.com/hack007x/veil_poc
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://www.wlaqsys.com/page/4
- https://www.tutusec.com/page/10?orderby=comment_count
- https://github.com/kk12-30/2025hvv
- https://www.yingjikeji.cn/sys-nd/667.html
---

# 金和OA-C6系统 /jc6/servlet/ActionDataSet XML 外部实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yl8jfgHlH0Najy9ouVdG1hplepSXOLTQ1UeOctk-GJvZMFJkpQ2nE4lYlaAN4jAcFiis5G-ozlbjmA6ZKeu3cOcjl5dRnlgeLZIDw213gVVWse7WHGY2NAtXPbM77Ed3od1f4w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XML外部实体注入,HW-2025
- **影响产品**：金和OA-C6
- **收录日期**：2025-07-04
- **PoC 状态**：Not yet public

## 描述

金和OA-C6系统的接口ActionDataSet存在XML外部实体注入（XXE）漏洞。攻击者可以通过构造恶意的XML数据包，利用该漏洞读取服务器上的任意文件或发起SSRF攻击，从而获取敏感数据或对内部网络进行进一步的攻击，存在较大的安全隐患。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA-C6%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3ActionDataSet%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://github.com/hack007x/veil_poc
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://www.wlaqsys.com/page/4
- https://www.tutusec.com/page/10?orderby=comment_count
- https://github.com/kk12-30/2025hvv
- https://www.yingjikeji.cn/sys-nd/667.html
