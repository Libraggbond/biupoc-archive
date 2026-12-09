---
title: 短视频矩阵营销系统 /static/admin/upload_file/php/upload.php 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 短视频矩阵营销系统
published: '2025-02-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/16HVhMoyUczi6zXAlM1I2-ieaENVrylGhwlOd8Bii-uSkM-p9rEQjWy_EuKyu8HpPJyFVLjk1oG1sLXvUlVbMAU57rlFf_6-CspQd0bwufQgRmrloOGejdTT3BvlnJBvNQ2oWth-iGGBWrKomg
references:
- https://www.ddpoc.com/DVB-2024-6915.html
- https://www.ddpoc.com/DVB-2024-6894.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://cn-sec.com/archives/2842812.html
- https://zhuanlan.zhihu.com/p/4249525215
---

# 短视频矩阵营销系统 /static/admin/upload_file/php/upload.php 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/16HVhMoyUczi6zXAlM1I2-ieaENVrylGhwlOd8Bii-uSkM-p9rEQjWy_EuKyu8HpPJyFVLjk1oG1sLXvUlVbMAU57rlFf_6-CspQd0bwufQgRmrloOGejdTT3BvlnJBvNQ2oWth-iGGBWrKomg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：短视频矩阵营销系统
- **收录日期**：2025-02-08
- **PoC 状态**：Not yet public

## 描述

短视频矩阵营销系统是一款用于短视频内容管理和营销的系统，提供多种功能以支持用户进行短视频矩阵化运营。系统的 /static/admin/upload_file/php/upload.php 接口存在文件上传漏洞，攻击者可以利用该漏洞上传恶意文件，从而控制服务器或执行恶意操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6915.html
- https://www.ddpoc.com/DVB-2024-6894.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://cn-sec.com/archives/2842812.html
- https://zhuanlan.zhihu.com/p/4249525215
