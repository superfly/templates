class FlyClientIp
  def initialize(app)
    @app = app
  end

  def call(env)
    if (ip = env["HTTP_FLY_CLIENT_IP"]).present?
      env["REMOTE_ADDR"] = ip
      %w[HTTP_X_FORWARDED_FOR HTTP_CLIENT_IP].each { |name| env.delete(name) }
    end
    @app.call(env)
  end
end

Rails.application.config.middleware.insert_before ActionDispatch::RemoteIp, FlyClientIp
