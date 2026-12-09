---
title: 短视频矩阵营销系统 /index.php/admin/Userinfo/poihuoqu 文件读取漏洞
cve: ''
severity: 低危
type: 文件读取
vendor: ''
product: 短视频矩阵营销系统
published: '2024-11-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/IM6UNoFlIdQnxv4sotvVq5ubKnJV2FhNvRuF1iMq5Vd9kFpKYz4yFB37ZX1D4WZJsmui7s-xNhF22nfih-SDXEiBCauGgKQ0f33g9opDQ6dJZbrEhvgtl8OyCgLt0qWhJ3fJ3tHe7EG4oc18
references:
- https://www.ddpoc.com/DVB-2024-6894.html
- https://cn-sec.com/archives/3095440.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
---

# 短视频矩阵营销系统 /index.php/admin/Userinfo/poihuoqu 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/IM6UNoFlIdQnxv4sotvVq5ubKnJV2FhNvRuF1iMq5Vd9kFpKYz4yFB37ZX1D4WZJsmui7s-xNhF22nfih-SDXEiBCauGgKQ0f33g9opDQ6dJZbrEhvgtl8OyCgLt0qWhJ3fJ3tHe7EG4oc18) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：文件读取
- **影响产品**：短视频矩阵营销系统
- **收录日期**：2024-11-08
- **PoC 状态**：Not yet public

## 描述

短视频矩阵营销系统是由北京华益云数据科技有限公司开发的一款产品，这家公司专注于抖音短视频矩阵营销系统的研发，致力于为企业提供全方位的短视频营销解决方案。华益云抖销短视频矩阵系统可以帮助企业快速搭建多个短视频账号，实现内容的批量制作和发布，提高企业在抖音平台的曝光度和影响力。短视频矩阵营销系统poihuoqu接口处存在文件读取漏洞，攻击者可以利用该漏洞访问服务器上的任意文件，包括密码文件、配置文件等，从而获取系统权限和敏感信息。此外，攻击者还可以利用该漏洞读取应用程序中的敏感数据，如数据库凭据、API密钥等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6894.html
- https://cn-sec.com/archives/3095440.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
