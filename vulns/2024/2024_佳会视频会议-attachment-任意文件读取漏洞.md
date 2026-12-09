---
title: 佳会视频会议 /attachment 任意文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: 佳会
published: '2024-06-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ESEbsrtYPtHTYw9B_a8hLZhYrO40qmzItBSaPkG68JiQWDjdI896LSvxaGNy_qBEM6ehXl1HzJrg3DKGbxDERpKpEp9PGiU9jp3xoMyczr4
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E4%BD%B3%E4%BC%9A%E8%A7%86%E9%A2%91%E4%BC%9A%E8%AE%AE/%E4%BD%B3%E4%BC%9A%E8%A7%86%E9%A2%91%E4%BC%9A%E8%AE%AEattachment%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96.md
- https://cn-sec.com/archives/2763010.html
- https://cn-sec.com/archives/2761748.html
- https://blog.csdn.net/weixin_45790890/article/details/142219173
- https://www.gitlink.org.cn/dnrops/2024-HW-PocLib
---

# 佳会视频会议 /attachment 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ESEbsrtYPtHTYw9B_a8hLZhYrO40qmzItBSaPkG68JiQWDjdI896LSvxaGNy_qBEM6ehXl1HzJrg3DKGbxDERpKpEp9PGiU9jp3xoMyczr4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：佳会
- **收录日期**：2024-06-17
- **PoC 状态**：Not yet public

## 描述

佳会视频会议是由杭州叁体网络科技有限公司开发的一款线上视频会议软件，叁体·佳会3.0是业内首家兼容HTML5/WebRTC技术的网络会议产品,无需下载任何客户端与插件，即可开启视频会议，无需下载插件即可分享屏幕,甚至只需要用微信/QQ扫描二维码，就能加入视频会议。其attachment接口存在任意文件读取漏洞，未经身份认证恶意攻击者可以读取系统重要文件（如系统配置文件、数据库配置文件）等等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E4%BD%B3%E4%BC%9A%E8%A7%86%E9%A2%91%E4%BC%9A%E8%AE%AE/%E4%BD%B3%E4%BC%9A%E8%A7%86%E9%A2%91%E4%BC%9A%E8%AE%AEattachment%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96.md
- https://cn-sec.com/archives/2763010.html
- https://cn-sec.com/archives/2761748.html
- https://blog.csdn.net/weixin_45790890/article/details/142219173
- https://www.gitlink.org.cn/dnrops/2024-HW-PocLib
