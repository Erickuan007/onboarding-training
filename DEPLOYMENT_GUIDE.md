# 合思入职培训视频部署指南

本指南将帮助您将入职培训视频页面部署到公网，使新员工可以通过链接访问。

## 本地访问方式（已配置）

当前您的培训视频页面已在本地服务器上运行：
- 访问地址：http://localhost:8000/onboarding_player.html

## 公网部署方案

### 方案一：使用GitHub Pages（推荐，免费）

GitHub Pages是一个免费的静态网站托管服务，适合部署您的入职培训页面。

#### 步骤：

1. **注册GitHub账号**
   - 访问 https://github.com/signup 注册账号

2. **创建新仓库**
   - 登录后，点击右上角的「+」号，选择「New repository」
   - 仓库名称建议使用：`onboarding-training`
   - 选择「Public」公开仓库
   - 点击「Create repository」

3. **安装Git（如未安装）**
   - 检查是否已安装：`git --version`
   - 如未安装，访问 https://git-scm.com/download/mac 下载安装

4. **将本地项目上传到GitHub**
   
   在项目目录（`/Users/liyongkuan/Documents/trae_projects`）执行以下命令：
   
   ```bash
   # 初始化Git仓库
   git init
   
   # 配置Git用户信息
   git config user.name "您的GitHub用户名"
   git config user.email "您的GitHub邮箱"
   
   # 添加所有文件
   git add .
   
   # 提交代码
   git commit -m "Initial commit"
   
   # 关联GitHub仓库（替换为您的仓库地址）
   git remote add origin https://github.com/您的用户名/onboarding-training.git
   
   # 推送代码到GitHub
   git push -u origin master
   ```

5. **启用GitHub Pages**
   - 进入GitHub仓库页面，点击「Settings」
   - 选择「Pages」选项
   - 在「Branch」下拉菜单中选择「master」
   - 点击「Save」
   - 稍等几分钟，您的网站将通过 `https://您的用户名.github.io/onboarding-training/onboarding_player.html` 访问

### 方案二：使用Netlify（免费，更简单）

Netlify提供了更简单的部署方式，支持直接拖拽上传文件。

#### 步骤：

1. **注册Netlify账号**
   - 访问 https://app.netlify.com/signup 注册账号

2. **部署网站**
   - 登录后，点击「Add new site」→「Deploy manually」
   - 拖拽项目文件夹（`/Users/liyongkuan/Documents/trae_projects`）到上传区域
   - 等待部署完成

3. **获取访问链接**
   - 部署完成后，Netlify将提供一个随机生成的访问链接
   - 完整访问地址：`https://随机生成的域名/onboarding_player.html`

### 方案三：使用阿里云OSS（适合国内访问）

如果新员工主要在国内访问，建议使用阿里云OSS服务。

#### 步骤：

1. **注册阿里云账号**
   - 访问 https://www.aliyun.com/ 注册账号

2. **开通OSS服务**
   - 登录阿里云控制台，搜索并进入「OSS对象存储」
   - 点击「立即开通」

3. **创建Bucket**
   - 点击「创建Bucket」
   - 填写Bucket名称，选择地域（建议选择靠近用户的地域）
   - 访问权限选择「公共读」
   - 点击「确定」

4. **上传文件**
   - 进入创建的Bucket，点击「文件管理」→「上传文件」
   - 上传项目所有文件（包括HTML、视频等）

5. **开启静态网站托管**
   - 进入Bucket设置，选择「静态网站托管」
   - 点击「开启」
   - 主页设置为：`onboarding_player.html`
   - 点击「保存」

6. **获取访问地址**
   - 静态网站托管设置页面将显示访问域名
   - 完整访问地址：`http://您的Bucket域名/onboarding_player.html`

## 视频文件优化建议

为了提高访问速度和兼容性，建议对视频文件进行优化：

1. **压缩视频**
   - 使用HandBrake（https://handbrake.fr/）工具压缩视频
   - 建议视频码率控制在1-2Mbps
   - 分辨率保持720p即可

2. **检查格式**
   - 确保视频格式为MP4
   - 视频编码为H.264
   - 音频编码为AAC

## 部署后测试

部署完成后，请进行以下测试：

1. 使用不同设备（电脑、手机）访问部署链接
2. 测试视频播放是否流畅
3. 测试章节切换和自动跳转功能
4. 确保编辑模式需要密码验证

## 常见问题排查

1. **视频无法播放**
   - 检查视频路径是否正确
   - 确认视频格式是否兼容HTML5播放器
   - 检查视频文件是否已成功上传

2. **页面访问404**
   - 检查URL路径是否正确
   - 确认文件已成功上传到正确位置
   - 等待部署完成（可能需要几分钟）

3. **加载速度慢**
   - 考虑使用CDN加速服务
   - 压缩视频文件大小
   - 选择靠近用户的服务器地域

## 联系支持

如果在部署过程中遇到问题，可以通过以下方式获取帮助：
- GitHub Pages文档：https://pages.github.com/
- Netlify文档：https://docs.netlify.com/
- 阿里云OSS文档：https://help.aliyun.com/document_detail/31802.html

---

**负责人**：入职培训项目组