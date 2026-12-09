---
title: 用友GRP-U8 ReturnForWcp 远程代码执行漏洞
cve: ''
severity: 严重
type: XXE
vendor: 用友
product: 用友GRP-U8
published: '2023-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ZQ4FWInHjgSq7QYk3rNbnqzEC0EqiGJojtgECto0s-otIv_26G3NP7nq4f5ONWiiXRof0okJ63R6dxTG1WA6ZT9zL7C4nJwiUvTEZw8
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BGRP-U8-PayReturnForWcp%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://ddpoc.com/DVB-2025-8899.html
- https://gitee.com/hxyue/POC1/blob/main/%E7%94%A8%E5%8F%8BGRP-U8-PayReturnForWcp%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2179623.html
- https://github.com/zan8in/kenyon-wong-docs
- https://unsafe.sh/go-199475.html
- https://blog.csdn.net/weixin_29483277/article/details/116467400
- https://www.hedysx.com/2684.html
---

# 用友GRP-U8 ReturnForWcp 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZQ4FWInHjgSq7QYk3rNbnqzEC0EqiGJojtgECto0s-otIv_26G3NP7nq4f5ONWiiXRof0okJ63R6dxTG1WA6ZT9zL7C4nJwiUvTEZw8) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：XXE
- **影响产品**：用友GRP-U8
- **收录日期**：2023-11-21
- **PoC 状态**：Not yet public

## 描述

用友GRP-U8内控管理软件/servlet/PayReturnForWcp接口处存在xxe漏洞，攻击者可利用xxe漏洞组合内部axis组件的AdminService部署恶意类service，使用外部实体%name来加载"http://xxxx/services/AdminService?method=xx" 远程URL，调用javax.elELProcessor，部署成功后可写入恶意后门文件，可导致服务器失陷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BGRP-U8-PayReturnForWcp%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://ddpoc.com/DVB-2025-8899.html
- https://gitee.com/hxyue/POC1/blob/main/%E7%94%A8%E5%8F%8BGRP-U8-PayReturnForWcp%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2179623.html
- https://github.com/zan8in/kenyon-wong-docs
- https://unsafe.sh/go-199475.html
- https://blog.csdn.net/weixin_29483277/article/details/116467400
- https://www.hedysx.com/2684.html
