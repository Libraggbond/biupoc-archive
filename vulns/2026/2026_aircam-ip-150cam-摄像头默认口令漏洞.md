---
title: AirCam IP 150CAM 摄像头默认口令漏洞
cve: ''
severity: 中危
type: 两高一弱2025,默认口令
vendor: ''
product: AirCam IP 150CAM
published: '2026-01-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/n5kmuEhS-JKdeSTRLlJD7E2TolWdIBNZRmGN5Bxfrh18__LplYOAMSPtoTfCBuedjKCGV_pQ_7VvdQOEjc27pj_4VkfvA7g
references:
- https://www.cnblogs.com/kalixcn/p/17859536.html
- https://buaq.net/go-200318.html
- https://github.com/Awrrays/Frame-DefaultPass
- https://cn-sec.com/archives/2235990.html
- https://cn-sec.com/archives/2236746.html
- https://www.anquanke.com/post/id/247453
---

# AirCam IP 150CAM 摄像头默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/n5kmuEhS-JKdeSTRLlJD7E2TolWdIBNZRmGN5Bxfrh18__LplYOAMSPtoTfCBuedjKCGV_pQ_7VvdQOEjc27pj_4VkfvA7g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：两高一弱2025,默认口令
- **影响产品**：AirCam IP 150CAM
- **收录日期**：2026-01-09
- **PoC 状态**：Not yet public

## 描述

AirCam IP 150CAM摄像头存在弱口令漏洞，其默认用户名为“admin”，默认密码为“airlive”。如果用户在使用过程中未及时修改默认密码，攻击者就可以利用这个弱口令登录摄像头的管理界面，获取摄像头的控制权，进而可能进行查看实时监控画面、下载视频录像等非法操作，给用户的隐私和安全带来严重威胁。为了防范该漏洞，用户应尽快修改默认密码，设置包含大小写字母、数字和特殊字符的强密码，并定期更换密码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnblogs.com/kalixcn/p/17859536.html
- https://buaq.net/go-200318.html
- https://github.com/Awrrays/Frame-DefaultPass
- https://cn-sec.com/archives/2235990.html
- https://cn-sec.com/archives/2236746.html
- https://www.anquanke.com/post/id/247453
